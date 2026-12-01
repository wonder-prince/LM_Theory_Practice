# 教学说明：本文件用于使用 Janus-Pro-1B 根据文字生成一张 384×384 图片。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""使用 Janus-Pro-1B 根据文字生成一张 384×384 图片。"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np
import torch
from PIL import Image
from transformers import AutoConfig, AutoModelForCausalLM

from janus.models import MultiModalityCausalLM, VLChatProcessor


@torch.inference_mode()
def generate_image(
    model: MultiModalityCausalLM,
    processor: VLChatProcessor,
    prompt: str,
    device: torch.device,
    temperature: float = 1.0,
    cfg_weight: float = 5.0,
    image_size: int = 384,
    patch_size: int = 16,
) -> Image.Image:
    """按官方自回归流程逐个生成视觉 token，再解码为 RGB 图片。"""
    conversation = [
        {"role": "<|User|>", "content": prompt},
        {"role": "<|Assistant|>", "content": ""},
    ]
    formatted = processor.apply_sft_template_for_multi_turn_prompts(
        conversations=conversation,
        sft_format=processor.sft_format,
        system_prompt="",
    )
    formatted += processor.image_start_tag

    input_ids = torch.tensor(processor.tokenizer.encode(formatted), dtype=torch.long)
    # 两行分别表示“有条件提示”和“无条件提示”，用于 CFG 引导；只生成一张图以节省显存。
    tokens = torch.stack([input_ids, input_ids]).to(device)
    tokens[1, 1:-1] = processor.pad_id
    inputs_embeds = model.language_model.get_input_embeddings()(tokens)

    image_token_count = (image_size // patch_size) ** 2
    generated_tokens = torch.zeros((1, image_token_count), dtype=torch.int, device=device)
    past_key_values = None
    for index in range(image_token_count):
        outputs = model.language_model.model(
            inputs_embeds=inputs_embeds,
            use_cache=True,
            past_key_values=past_key_values,
        )
        past_key_values = outputs.past_key_values
        logits = model.gen_head(outputs.last_hidden_state[:, -1, :])
        # CFG 将有提示与无提示的预测拉开，使生成结果更贴近输入文字。
        guided_logits = logits[1::2] + cfg_weight * (logits[0::2] - logits[1::2])
        probabilities = torch.softmax(guided_logits / temperature, dim=-1)
        next_token = torch.multinomial(probabilities, num_samples=1)
        generated_tokens[:, index] = next_token.squeeze(-1)
        paired_token = torch.cat([next_token, next_token], dim=0).reshape(-1)
        inputs_embeds = model.prepare_gen_img_embeds(paired_token).unsqueeze(1)

    decoded = model.gen_vision_model.decode_code(
        generated_tokens,
        shape=[1, 8, image_size // patch_size, image_size // patch_size],
    )
    pixels = decoded.to(torch.float32).cpu().numpy().transpose(0, 2, 3, 1)
    pixels = np.clip((pixels + 1) / 2 * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(pixels[0])


def main() -> int:
    parser = argparse.ArgumentParser(description="Janus-Pro-1B 文生图")
    parser.add_argument("--model", type=Path, required=True)
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--result-json", type=Path, required=True)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    if not args.model.exists():
        raise FileNotFoundError(f"未找到 Janus-Pro-1B：{args.model}")
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    dtype = torch.bfloat16 if device.type == "cuda" and torch.cuda.is_bf16_supported() else (
        torch.float16 if device.type == "cuda" else torch.float32
    )
    torch.manual_seed(args.seed)
    if device.type == "cuda":
        torch.cuda.manual_seed_all(args.seed)

    started = time.perf_counter()
    processor: VLChatProcessor = VLChatProcessor.from_pretrained(str(args.model))
    # Janus 官方演示固定使用 eager attention，避免不同 Transformers 版本自动切换实现。
    config = AutoConfig.from_pretrained(str(args.model))
    language_config = config.language_config
    language_config._attn_implementation = "eager"
    model: MultiModalityCausalLM = AutoModelForCausalLM.from_pretrained(
        str(args.model), language_config=language_config,
        trust_remote_code=True, low_cpu_mem_usage=True
    )
    model = model.to(device=device, dtype=dtype).eval()
    image = generate_image(model, processor, args.prompt, device)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    image.save(args.output)

    result = {
        "prompt": args.prompt,
        "model": "deepseek-ai/Janus-Pro-1B",
        "device": str(device),
        "size": list(image.size),
        "seed": args.seed,
        "elapsed_seconds": round(time.perf_counter() - started, 3),
        "output_file": args.output.name,
    }
    args.result_json.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
