# 教学说明：本文件用于命令行复现六个视觉玩法，保存真实模型输出。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""命令行复现六个视觉玩法，保存真实模型输出。"""
from __future__ import annotations
import argparse
import json
import time
from pathlib import Path
from app import MODEL, OUTPUT_DIR, SAMPLE_DIR, api_json, prepare_images

LABS = {
    "vision": ("概括画面并列出对象、颜色、数量、空间关系和可读文字。", ["poster.png"]),
    "ocr": ("读取活动名、日期、时间、地点、报名码，只输出JSON；看不清填null。", ["poster.png"]),
    "multi": ("将输入编号，列出共同点、差异点，并为每条结论标注图片来源。", ["poster.png", "chart.png"]),
    "chart": ("转录类别和值，再给出最大值、最小值、极差和排序。", ["chart.png"]),
    "spatial": ("描述标题、日期、地点、报名码和图形的上下左右关系。", ["poster.png"]),
    "video": ("这些帧按时间排序，列出颜色变化顺序和转场。", ["sequence_silent.mp4"]),
}

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lab", choices=LABS, required=True)
    parser.add_argument(
        "--input",
        nargs="+",
        type=Path,
        help="可选：使用一个或多个自选图片/短视频替换该玩法的课堂样例",
    )
    args = parser.parse_args()
    prompt, names = LABS[args.lab]
    paths = args.input if args.input else [SAMPLE_DIR / name for name in names]
    missing = [str(path) for path in paths if not path.is_file()]
    if missing:
        parser.error("输入文件不存在：" + "、".join(missing))
    images, sources = prepare_images(paths, 6)
    started = time.perf_counter()
    raw = api_json("/api/chat", {"model": MODEL, "stream": False,
        "messages": [{"role": "user", "content": prompt, "images": images}],
        "options": {"temperature": 0.2, "num_ctx": 4096}})
    record = {"lab": args.lab, "model": MODEL, "prompt": prompt, "sources": sources,
              "response": raw.get("message", {}).get("content", ""),
              "elapsed_seconds": round(time.perf_counter() - started, 3), "eval_count": raw.get("eval_count")}
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / f"vision_{args.lab}_{int(time.time())}.json"
    target.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    print(record["response"])
    print(f"PASS {target}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
