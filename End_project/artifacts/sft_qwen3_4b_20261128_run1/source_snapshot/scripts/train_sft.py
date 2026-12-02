"""Qwen3 NF4 QLoRA SFT. Run explicitly only after data review and GPU smoke approval."""
import argparse
from datetime import datetime
import importlib.metadata
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from sft_data import AssistantCollator, encode_record, source_hashes
from sft_training import checked_records, load_config, model_signature


def save_json(path, value):
    path = Path(path)
    temporary = path.with_name(path.name + '.tmp')
    for attempt in range(10):
        try:
            temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
            temporary.replace(path)
            return
        except PermissionError:
            if attempt == 9:
                raise
            time.sleep(min(0.05 * 2 ** attempt, 1))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', type=Path, default=ROOT / 'configs/sft_qwen3_4b.json')
    parser.add_argument('--output-dir')
    parser.add_argument('--max-length', type=int)
    parser.add_argument('--min-train-tasks', type=int)
    parser.add_argument('--max-steps', type=int, help='Explicit short smoke run; not a completed course SFT run')
    parser.add_argument('--smoke-longest', action='store_true', help='With --max-steps 1, use longest train/val samples')
    parser.add_argument('--check-data', action='store_true', help='Tokenizer and data checks only; no model/GPU load')
    parser.add_argument('--inspect-config', action='store_true', help='Print resolved config only; no data/model load')
    args = parser.parse_args(argv)
    try:
        config = load_config(args.config, {'output_dir': args.output_dir, 'max_length': args.max_length,
                                          'min_train_tasks': args.min_train_tasks})
        if args.max_steps is not None and args.max_steps < 1:
            raise ValueError('max-steps必须为正整数')
        if args.smoke_longest and args.max_steps != 1:
            raise ValueError('smoke-longest必须与max-steps 1一起使用')
        if args.inspect_config:
            print(json.dumps(config, ensure_ascii=False, indent=2))
            return 0
        output = Path(config['output_dir'])
        if output.exists() and not args.check_data:
            raise ValueError('训练输出目录已存在，请指定新目录，避免覆盖checkpoint')
        train, val = checked_records(config)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.error(str(exc))

    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(config['model_dir'], local_files_only=True)
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token = tokenizer.eos_token
    tokenizer.padding_side = 'right'
    try:
        # Encode and reject overlength sequences BEFORE allocating a CUDA model.
        encoded_train = [encode_record(tokenizer, row, config['max_length']) for row in train]
        encoded_val = [encode_record(tokenizer, row, config['max_length']) for row in val]
    except ValueError as exc:
        parser.error(str(exc))
    if args.smoke_longest:
        train_index = max(range(len(encoded_train)), key=lambda i: len(encoded_train[i]['input_ids']))
        val_index = max(range(len(encoded_val)), key=lambda i: len(encoded_val[i]['input_ids']))
        train, encoded_train = [train[train_index]], [encoded_train[train_index]]
        val, encoded_val = [val[val_index]], [encoded_val[val_index]]
    stats = {name: {'tasks': len({r['task_id'] for r in rows}), 'decisions': len(rows),
                    'max_tokens': max(len(r['input_ids']) for r in encoded),
                    'supervised_tokens': sum(sum(x != -100 for x in r['labels']) for r in encoded)}
             for name, rows, encoded in (('train', train, encoded_train), ('val', val, encoded_val))}
    print(json.dumps(stats, ensure_ascii=False, indent=2), flush=True)
    if args.check_data:
        return 0

    import torch
    from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
    from transformers import (AutoModelForCausalLM, BitsAndBytesConfig, Trainer,
                              TrainerCallback, TrainingArguments, set_seed)
    from sft_loss import assistant_token_loss

    class AssistantTokenTrainer(Trainer):
        def compute_loss(self, model, inputs, return_outputs=False, num_items_in_batch=None):
            loss, outputs = assistant_token_loss(model, inputs, num_items_in_batch)
            return (loss, outputs) if return_outputs else loss
    if not torch.cuda.is_available() or not torch.cuda.is_bf16_supported():
        parser.error('此配置需要支持BF16的CUDA GPU；先检查独立SFT环境')
    set_seed(config['seed'])
    torch.set_num_threads(config['cpu_threads'])
    # cu118 Windows has no FlashAttention build. Keep fused cuDNN enabled for
    # long-sequence training and fail fast rather than allocating quadratic math attention.
    torch.backends.cuda.enable_cudnn_sdp(True)
    torch.backends.cuda.enable_math_sdp(False)
    output.mkdir(parents=True, exist_ok=False)
    versions = {name: importlib.metadata.version(name) for name in
                ('torch', 'transformers', 'peft', 'accelerate', 'bitsandbytes', 'numpy', 'langgraph')}
    frozen = {'config': config, 'max_steps': args.max_steps, 'smoke_longest': args.smoke_longest,
              'selected_task_ids': {'train': sorted({r['task_id'] for r in train}),
                                    'val': sorted({r['task_id'] for r in val})},
              'data': stats, 'versions': versions,
              'source_hashes': source_hashes(), 'base_model_signature': model_signature(config['model_dir']),
              'training_source_hashes': {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
                                        for name in ('scripts/train_sft.py', 'sft_training.py', 'sft_loss.py',
                                                     'local_model_backend.py', 'scripts/run_local_qwen.py')},
              'python': sys.version, 'gpu': torch.cuda.get_device_name(0), 'cuda': torch.version.cuda,
              'started_at': datetime.now().astimezone().isoformat(),
              'purpose': 'smoke' if args.max_steps else 'sft',
              'selection': 'lowest validation assistant-token loss; no held-out test access',
              'data_manifests': {split: json.loads(Path(config[split + '_file']).with_suffix('.manifest.json')
                                                  .read_text(encoding='utf-8')) for split in ('train', 'val')}}
    save_json(output / 'training_manifest.json', frozen)
    for name in frozen['source_hashes'].keys() | frozen['training_source_hashes'].keys():
        snapshot = output / 'source_snapshot' / name
        snapshot.parent.mkdir(parents=True, exist_ok=True)
        snapshot.write_bytes((ROOT / name).read_bytes())
    with (output / 'requirements.freeze.txt').open('w', encoding='utf-8') as stream:
        subprocess.run([sys.executable, '-m', 'pip', 'freeze'], stdout=stream, check=True)
    status = {'phase': 'loading_model', 'training_complete': False, 'pid': os.getpid()}
    save_json(output / 'training_status.json', status)
    if os.name == 'nt':
        import ctypes
        status['automatic_sleep_inhibited'] = bool(ctypes.windll.kernel32.SetThreadExecutionState(0x80000001))

    class ProgressCallback(TrainerCallback):
        def on_step_end(self, args, state, control, **kwargs):
            status.update(global_step=state.global_step, total_steps=state.max_steps,
                          epoch=state.epoch, peak_allocated_mib=round(torch.cuda.max_memory_allocated() / 1024**2, 2))
            save_json(output / 'training_status.json', status)

        def on_log(self, args, state, control, logs=None, **kwargs):
            if logs:
                with (output / 'training_log.jsonl').open('a', encoding='utf-8') as stream:
                    stream.write(json.dumps({'step': state.global_step, 'time': datetime.now().astimezone().isoformat(),
                                             **logs}, ensure_ascii=False) + '\n')

        def on_save(self, args, state, control, **kwargs):
            checkpoint = output / f'checkpoint-{state.global_step}'
            save_json(checkpoint / 'training_manifest.json', frozen)
            status['latest_checkpoint'] = str(checkpoint)
            save_json(output / 'training_status.json', status)
    try:
        quantization = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type='nf4',
                                         bnb_4bit_use_double_quant=True,
                                         bnb_4bit_compute_dtype=torch.bfloat16)
        model = AutoModelForCausalLM.from_pretrained(
            config['model_dir'], local_files_only=True, quantization_config=quantization,
            torch_dtype=torch.bfloat16, device_map={'': 0}, attn_implementation='sdpa')
        model.config.use_cache = False
        model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=True,
                                               gradient_checkpointing_kwargs={'use_reentrant': False})
        # Restore frozen floating weights to their pretrained BF16 precision.
        # Qwen RMSNorm computes variance in FP32 internally. FP32 norm weights
        # otherwise promote the MLP output and every residual checkpoint to FP32.
        # PEFT's newly created trainable LoRA parameters remain FP32.
        for parameter in model.parameters():
            if not parameter.requires_grad and parameter.dtype == torch.float32:
                parameter.data = parameter.data.to(torch.bfloat16)
        torch.cuda.empty_cache()
        model = get_peft_model(model, LoraConfig(
            task_type='CAUSAL_LM', r=config['lora_r'], lora_alpha=config['lora_alpha'],
            lora_dropout=config['lora_dropout'], target_modules=config['target_modules'], bias='none'))
        model.print_trainable_parameters()
        trainable = [p for p in model.parameters() if p.requires_grad]
        if not trainable or any(p.requires_grad for name, p in model.named_parameters() if 'lora_' not in name):
            raise RuntimeError('LoRA参数冻结检查失败')
        initial_adapters = {name: p.detach().cpu().clone() for name, p in model.named_parameters()
                            if p.requires_grad}
        torch.cuda.reset_peak_memory_stats()
        training_args = TrainingArguments(
            output_dir=str(output), num_train_epochs=config['num_train_epochs'],
            max_steps=args.max_steps if args.max_steps else -1,
            per_device_train_batch_size=config['per_device_train_batch_size'], per_device_eval_batch_size=1,
            gradient_accumulation_steps=config['gradient_accumulation_steps'],
            learning_rate=config['learning_rate'], warmup_ratio=config['warmup_ratio'],
            weight_decay=config['weight_decay'], lr_scheduler_type='cosine', optim='adamw_torch',
            bf16=True, bf16_full_eval=False, gradient_checkpointing=True,
            gradient_checkpointing_kwargs={'use_reentrant': False},
            eval_strategy='epoch', save_strategy='epoch', save_total_limit=2,
            load_best_model_at_end=True, metric_for_best_model='eval_loss', greater_is_better=False,
            prediction_loss_only=True, logging_steps=config['logging_steps'], logging_first_step=True,
            seed=config['seed'], data_seed=config['seed'], report_to=[],
            dataloader_num_workers=0, remove_unused_columns=False, label_names=['labels'], save_safetensors=True)
        trainer = AssistantTokenTrainer(model=model, args=training_args, train_dataset=encoded_train,
                          eval_dataset=encoded_val, data_collator=AssistantCollator(tokenizer.pad_token_id),
                          processing_class=tokenizer, callbacks=[ProgressCallback()])
        # compute_loss divides summed CE by all supervised tokens in the current
        # accumulation group. Transformers 4.55 must not divide by GA again.
        trainer.model_accepts_loss_kwargs = True
        if trainer.accelerator.num_processes != 1:
            raise RuntimeError('此入口仅验证单GPU训练')
        status['phase'] = 'training'
        save_json(output / 'training_status.json', status)
        outcome = trainer.train()
        if not trainer.state.global_step:
            raise RuntimeError('没有完成optimizer step')
        max_delta = max((p.detach().cpu() - initial_adapters[name]).abs().max().item()
                        for name, p in model.named_parameters() if p.requires_grad)
        if not math.isfinite(outcome.metrics['train_loss']) or not math.isfinite(max_delta) or max_delta <= 0:
            raise RuntimeError('训练loss非有限值或LoRA权重没有有效更新')
        metrics = {**outcome.metrics, **trainer.evaluate(),
                   'max_adapter_weight_delta': max_delta,
                   'global_step': trainer.state.global_step,
                   'best_checkpoint': trainer.state.best_model_checkpoint,
                   'best_eval_loss': trainer.state.best_metric,
                   'peak_allocated_mib': round(torch.cuda.max_memory_allocated() / 1024**2, 2)}
        adapter = output / 'adapter'
        trainer.save_model(str(adapter))
        tokenizer.save_pretrained(adapter)
        save_json(adapter / 'training_manifest.json', frozen)
        trainer.save_state()
        save_json(output / 'metrics.json', metrics)
        status.update(phase='finished', training_complete=True, global_step=trainer.state.global_step,
                      formal_sft_complete=args.max_steps is None and stats['train']['tasks'] >= 150,
                      best_checkpoint=trainer.state.best_model_checkpoint)
    except BaseException as exc:
        status.update(phase='failed', error_type=type(exc).__name__)
        raise
    finally:
        if os.name == 'nt':
            ctypes.windll.kernel32.SetThreadExecutionState(0x80000000)
        status['finished_at'] = datetime.now().astimezone().isoformat()
        save_json(output / 'training_status.json', status)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
