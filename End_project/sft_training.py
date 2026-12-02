"""Configuration and integrity checks shared by the SFT command and inference."""
import hashlib
import json
import math
from pathlib import Path

from sft_data import ROOT, digest, load_records


def adapter_signature(directory):
    checksums = {}
    for name in ('adapter_model.safetensors', 'adapter_config.json', 'training_manifest.json'):
        with (Path(directory) / name).open('rb') as stream:
            checksums[name] = hashlib.file_digest(stream, 'sha256').hexdigest()
    return digest(checksums)


def model_signature(directory):
    directory = Path(directory)
    files = sorted(set(directory.glob('*.safetensors')) | set(directory.glob('*.json'))
                   | set(directory.glob('*.jinja')) | set(directory.glob('*.txt')))
    if not list(directory.glob('*.safetensors')):
        raise ValueError('本地模型缺少safetensors权重')
    result = {}
    for path in files:
        with path.open('rb') as stream:
            result[path.name] = hashlib.file_digest(stream, 'sha256').hexdigest()
    return result


def load_config(path, overrides=None):
    config = json.loads(Path(path).read_text(encoding='utf-8'))
    config.update({k: v for k, v in (overrides or {}).items() if v is not None})
    for name in ('model_dir', 'train_file', 'val_file', 'output_dir'):
        value = Path(config[name])
        config[name] = str((value if value.is_absolute() else ROOT / value).resolve())
    integers = ('max_length', 'min_train_tasks', 'per_device_train_batch_size',
                'gradient_accumulation_steps', 'lora_r', 'lora_alpha', 'logging_steps', 'cpu_threads')
    for key in integers:
        if type(config[key]) is not int or config[key] < 1:
            raise ValueError(f'{key}必须为正整数')
    for key in ('learning_rate', 'num_train_epochs'):
        if not isinstance(config[key], (int, float)) or not math.isfinite(config[key]) or config[key] <= 0:
            raise ValueError(f'{key}必须是有限正数')
    for key in ('warmup_ratio', 'lora_dropout'):
        if not 0 <= config[key] < 1:
            raise ValueError(f'{key}必须在[0,1)')
    if type(config['seed']) is not int or config['seed'] < 0:
        raise ValueError('seed必须是非负整数')
    if config['weight_decay'] < 0 or not math.isfinite(config['weight_decay']):
        raise ValueError('weight_decay必须是有限非负数')
    if (not isinstance(config['target_modules'], list) or not config['target_modules']
            or not all(isinstance(x, str) and x for x in config['target_modules'])):
        raise ValueError('target_modules必须为非空模块名列表')
    return config


def checked_records(config):
    train = load_records(config['train_file'], 'train')
    val = load_records(config['val_file'], 'val')
    train_ids, val_ids = ({r['task_id'] for r in rows} for rows in (train, val))
    if train_ids & val_ids:
        raise ValueError('train和val存在任务重叠')
    if len(train_ids) < config['min_train_tasks']:
        raise ValueError(f"只有{len(train_ids)}个训练任务，要求至少{config['min_train_tasks']}个；"
                         '任务数不是决策样本条数')
    schemas = {json.dumps(r['tools'], sort_keys=True) for r in train + val}
    if len(schemas) != 1:
        raise ValueError('train/val工具schema不一致')
    return train, val
