"""使用 Piper 中文声音模型把文字合成为 WAV 音频。"""

from __future__ import annotations

import argparse
import json
import time
import wave
from pathlib import Path

from piper import PiperVoice, SynthesisConfig


def main() -> int:
    parser = argparse.ArgumentParser(description="Piper 本地中文语音合成")
    parser.add_argument("--model", type=Path, required=True)
    parser.add_argument("--text", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--result-json", type=Path, required=True)
    parser.add_argument("--length-scale", type=float, default=1.0)
    args = parser.parse_args()

    if not args.model.exists() or not Path(f"{args.model}.json").exists():
        raise FileNotFoundError(f"未找到 Piper 声音模型或配置：{args.model}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    # Piper 默认使用 ONNX Runtime 的 CPU 执行器，不占用视觉模型所需显存。
    # download_dir 指向声音目录，使中文分词资源固定保存在 models/piper/g2pW。
    voice = PiperVoice.load(args.model, use_cuda=False, download_dir=args.model.parent)
    config = SynthesisConfig(length_scale=args.length_scale)
    with wave.open(str(args.output), "wb") as wav_file:
        voice.synthesize_wav(args.text, wav_file, syn_config=config)

    with wave.open(str(args.output), "rb") as wav_file:
        duration = wav_file.getnframes() / wav_file.getframerate()
    result = {
        "text": args.text,
        "model": args.model.stem,
        "device": "CPU",
        "length_scale": args.length_scale,
        "audio_seconds": round(duration, 3),
        "elapsed_seconds": round(time.perf_counter() - started, 3),
        "output_file": args.output.name,
    }
    args.result_json.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
