# 教学说明：本文件用于第十一周本地视觉多模态实验室：FastAPI 页面 + Ollama Qwen2.5-VL-3B。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""第十一周本地视觉多模态实验室：FastAPI 页面 + Ollama Qwen2.5-VL-3B。"""

from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
WEB_DIR = ROOT / "web"
SAMPLE_DIR = ROOT / "samples"
OUTPUT_DIR = ROOT / "outputs"
UPLOAD_DIR = OUTPUT_DIR / "uploads"
IMAGE_MODEL_DIR = ROOT / "models" / "Janus-Pro-1B"
PIPER_MODEL = ROOT / "models" / "piper" / "zh_CN-huayan-medium.onnx"
MODEL = "qwen2.5vl:3b-q4_K_M"
OLLAMA_API = "http://127.0.0.1:11434"

app = FastAPI(title="Qwen2.5-VL-3B 本地视觉多模态实验室", version="2.0")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
app.mount("/web", StaticFiles(directory=WEB_DIR), name="web")
app.mount("/samples", StaticFiles(directory=SAMPLE_DIR), name="samples")
app.mount("/outputs", StaticFiles(directory=OUTPUT_DIR), name="outputs")


class UploadPayload(BaseModel):
    name: str
    mime: str = "application/octet-stream"
    data_base64: str


class InferPayload(BaseModel):
    lab: str
    prompt: str = Field(min_length=1, max_length=5000)
    sample_files: list[str] = Field(default_factory=list)
    uploads: list[UploadPayload] = Field(default_factory=list)


class ImageGenerationPayload(BaseModel):
    prompt: str = Field(min_length=3, max_length=1000)
    seed: int = Field(default=42, ge=0, le=2_147_483_647)


class SpeechGenerationPayload(BaseModel):
    text: str = Field(min_length=1, max_length=500)
    length_scale: float = Field(default=1.0, ge=0.7, le=1.5)


def api_json(path: str, payload: dict | None = None, timeout: int = 300) -> dict:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = urllib.request.Request(
        OLLAMA_API + path,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST" if payload is not None else "GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise HTTPException(status_code=502, detail=f"Ollama 返回错误：{detail}") from exc
    except (urllib.error.URLError, TimeoutError) as exc:
        raise HTTPException(status_code=503, detail="Ollama 未启动，请先运行下载权重并启动.ps1") from exc


def ollama_state() -> dict:
    executable = shutil.which("ollama")
    if executable is None:
        candidate = Path.home() / "AppData/Local/Programs/Ollama/ollama.exe"
        try:
            executable = str(candidate) if candidate.is_file() else None
        except OSError:
            # 受限课堂账户可能无权读取 AppData；API 状态仍可独立检查。
            executable = None
    try:
        tags = api_json("/api/tags", timeout=3).get("models", [])
        names = [item.get("name", "") for item in tags]
        online = True
    except HTTPException:
        names, online = [], False
    model_ready = any(name == MODEL or name.startswith("qwen2.5vl:3b-q4_K_M") for name in names)
    return {"executable": executable, "online": online,
            "model_ready": model_ready, "models": names}


def unload_vision_model() -> None:
    """通知 Ollama 卸载视觉模型，为 4GB 显卡上的 Janus 生成任务腾出显存。"""
    try:
        api_json("/api/generate", {"model": MODEL, "keep_alive": 0}, timeout=30)
    except HTTPException:
        # 图像生成不依赖 Ollama；若 Ollama 未启动，仍继续运行 Janus。
        pass


def run_generation_script(script: str, arguments: list[str], result_file: Path,
                          timeout: int) -> dict:
    """在独立进程中运行生成模型，使任务结束后能够完整释放模型内存。"""
    command = [sys.executable, "-s", str(ROOT / "classroom" / script), *arguments,
               "--result-json", str(result_file)]
    creation_flags = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
    try:
        completed = subprocess.run(
            command, cwd=ROOT, capture_output=True, text=True, timeout=timeout,
            check=False, creationflags=creation_flags,
        )
    except subprocess.TimeoutExpired as exc:
        raise HTTPException(status_code=504, detail="生成任务超时，请缩短输入后重试") from exc
    if completed.returncode != 0:
        detail = (completed.stderr or completed.stdout or "未知错误").strip()
        raise HTTPException(status_code=500, detail=f"生成失败：{detail[-1500:]}")
    if not result_file.exists():
        raise HTTPException(status_code=500, detail="生成脚本未写出结果记录")
    return json.loads(result_file.read_text(encoding="utf-8"))


def save_upload(upload: UploadPayload) -> Path:
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    suffix = Path(upload.name).suffix.lower() or mimetypes.guess_extension(upload.mime) or ".bin"
    target = UPLOAD_DIR / f"{uuid.uuid4().hex}{suffix}"
    try:
        target.write_bytes(base64.b64decode(upload.data_base64, validate=True))
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"文件 {upload.name} 的 Base64 数据无效") from exc
    return target


def sample_video(path: Path, count: int) -> list[bytes]:
    try:
        import cv2
    except ImportError as exc:
        raise HTTPException(status_code=503, detail="视频抽帧需要 opencv-python") from exc
    capture = cv2.VideoCapture(str(path))
    total = max(1, int(capture.get(cv2.CAP_PROP_FRAME_COUNT)))
    indexes = sorted({round(i * (total - 1) / (count - 1)) for i in range(count)})
    frames: list[bytes] = []
    for index in indexes:
        capture.set(cv2.CAP_PROP_POS_FRAMES, index)
        ok, frame = capture.read()
        if ok:
            ok, encoded = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 88])
            if ok:
                frames.append(encoded.tobytes())
    capture.release()
    if not frames:
        raise HTTPException(status_code=400, detail=f"无法从视频 {path.name} 抽取画面")
    return frames


def resize_visual(data: bytes, max_edge: int) -> bytes:
    """等比例缩小发送给模型的副本；不修改 outputs/uploads 中的原文件。"""
    try:
        import cv2
        import numpy as np
    except ImportError as exc:
        raise HTTPException(status_code=503, detail="图片缩放需要 opencv-python 和 numpy") from exc
    image = cv2.imdecode(np.frombuffer(data, dtype=np.uint8), cv2.IMREAD_COLOR)
    if image is None:
        raise HTTPException(status_code=400, detail="无法解码图片")
    height, width = image.shape[:2]
    longest = max(height, width)
    if longest <= max_edge:
        return data
    scale = max_edge / longest
    resized = cv2.resize(
        image,
        (max(1, round(width * scale)), max(1, round(height * scale))),
        interpolation=cv2.INTER_AREA,
    )
    # PNG 避免界面文字和细线在 JPEG 压缩中进一步变模糊。
    ok, encoded = cv2.imencode(".png", resized, [cv2.IMWRITE_PNG_COMPRESSION, 3])
    if not ok:
        raise HTTPException(status_code=500, detail="图片缩放后编码失败")
    return encoded.tobytes()


def prepare_images(paths: list[Path], max_frames: int,
                   display_names: dict[Path, str] | None = None) -> tuple[list[str], list[str]]:
    image_ext = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}
    video_ext = {".mp4", ".avi", ".mov", ".mkv", ".webm"}
    # 图片越多，单张允许的分辨率越低，避免视觉 token 总量超过 8192。
    visual_count = sum(max_frames if path.suffix.lower() in video_ext else 1 for path in paths)
    max_edge = 1600 if visual_count == 1 else 1120 if visual_count == 2 else 896
    encoded: list[str] = []
    sources: list[str] = []
    for path in paths:
        source_name = (display_names or {}).get(path, path.name)
        if path.suffix.lower() in image_ext:
            model_input = resize_visual(path.read_bytes(), max_edge)
            encoded.append(base64.b64encode(model_input).decode("ascii"))
            sources.append(source_name)
        elif path.suffix.lower() in video_ext:
            frames = sample_video(path, max_frames)
            encoded.extend(
                base64.b64encode(resize_visual(frame, max_edge)).decode("ascii")
                for frame in frames
            )
            sources.extend(f"{source_name}#frame-{i + 1}" for i in range(len(frames)))
        else:
            raise HTTPException(status_code=400, detail=f"仅支持图片或短视频：{path.name}")
    if not encoded:
        raise HTTPException(status_code=400, detail="至少选择一张图片或一个短视频")
    return encoded, sources


def detect_repetition(text: str, threshold: int = 8) -> str | None:
    """检测模型是否陷入逐行重复；返回重复片段，正常时返回 None。"""
    # 捕获 @@@@@、!!!!! 等发生在同一行内的单字符生成退化。
    repeated_character = re.search(r"([^\s])\1{11,}", text)
    if repeated_character:
        return repeated_character.group(0)[:80]
    counts: dict[str, int] = {}
    for raw_line in text.splitlines():
        line = raw_line.strip()
        # 去掉列表编号，使“1. 铅笔”“2. 铅笔”按同一内容统计。
        line = re.sub(r"^\s*(?:[-*•]|\d+[.)、：:]?)\s*", "", line)
        # JSON 字段可能只是在缩进或末尾逗号上不同，也应视为同一行。
        normalized = re.sub(r"\s+", " ", line).strip(" ,")
        if len(normalized) < 2:
            continue
        counts[normalized] = counts.get(normalized, 0) + 1
        if counts[normalized] >= threshold:
            return normalized[:80]
    return None


@app.get("/")
def index():
    return FileResponse(WEB_DIR / "index.html")


@app.get("/api/status")
def status():
    state = ollama_state()
    gpu = None
    try:
        gpu = subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"],
                             capture_output=True, text=True, timeout=3, check=False).stdout.strip()
    except Exception:
        pass
    return {"model": MODEL, "server": "ready",
            "inference": "ready" if state["online"] and state["model_ready"] else "waiting",
            "ollama": state, "environment": {"gpu": gpu or "CPU / 未读取到 NVIDIA 信息"},
            "sample_count": len([p for p in SAMPLE_DIR.iterdir() if p.is_file()]),
            "generation": {
                "image_ready": (IMAGE_MODEL_DIR / "config.json").exists(),
                "speech_ready": PIPER_MODEL.exists() and Path(f"{PIPER_MODEL}.json").exists(),
            }}


@app.get("/api/results")
def results():
    rows = []
    for path in sorted(OUTPUT_DIR.glob("vision_*.json"), reverse=True):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        rows.append({"file": path.name, "lab": data.get("lab"), "sources": data.get("sources", []),
                     "seconds": data.get("elapsed_seconds"), "response_chars": len(data.get("response", ""))})
    return {"records": rows[:30]}


@app.post("/api/infer")
def infer(payload: InferPayload):
    state = ollama_state()
    if not state["online"]:
        raise HTTPException(status_code=503, detail="Ollama 服务未启动")
    if not state["model_ready"]:
        raise HTTPException(status_code=503, detail=f"模型未下载：请运行 ollama pull {MODEL}")
    paths: list[Path] = []
    display_names: dict[Path, str] = {}
    if payload.uploads:
        # 上传文件优先：只分析本次选择的内容，不再检查或混入课堂样例。
        for item in payload.uploads:
            saved = save_upload(item)
            paths.append(saved)
            # 推理记录使用用户看到的原始文件名，而不是服务器保存时生成的 UUID。
            display_names[saved] = Path(item.name).name
    else:
        # 未上传文件时才使用页面配置的课堂样例。
        missing: list[str] = []
        for name in payload.sample_files:
            candidate = SAMPLE_DIR / Path(name).name
            if candidate.exists():
                paths.append(candidate)
            else:
                missing.append(name)
        if missing:
            names = "、".join(missing)
            raise HTTPException(
                status_code=400,
                detail=f"未选择上传文件，且课堂样例不存在：{names}。请直接上传图片或视频后重试。",
            )
    # 网页端不提供抽帧密度控件；视频统一均匀抽取 6 帧。
    images, sources = prepare_images(paths, 6, display_names)
    prompt = payload.prompt
    if any("#frame-" in source for source in sources):
        prompt = "以下图片按时间顺序抽取自同一短视频；它们不包含音轨。\n" + prompt
    started = time.perf_counter()
    request_payload = {"model": MODEL, "stream": False,
        "messages": [{"role": "user", "content": prompt, "images": images}],
        # 限制最长输出并惩罚近期重复，降低密集画面触发循环生成的概率。
        "options": {"temperature": 0.2, "num_ctx": 8192, "num_predict": 512,
                    "repeat_penalty": 1.15, "repeat_last_n": 256}}
    if payload.lab == "ocr":
        # OCR 结构化提取要求 Ollama 只返回一个合法 JSON 对象。
        request_payload["format"] = "json"
    response = api_json("/api/chat", request_payload)
    elapsed = time.perf_counter() - started
    answer = response.get("message", {}).get("content", "").strip()
    repeated = detect_repetition(answer)
    if repeated:
        raise HTTPException(
            status_code=422,
            detail=f"模型输出出现明显重复循环（重复片段：{repeated}）。请缩小识别范围或更换图片后重试；本次结果未保存。",
        )
    record = {"lab": payload.lab, "model": MODEL, "prompt": payload.prompt, "sources": sources,
              "response": answer, "elapsed_seconds": round(elapsed, 3), "eval_count": response.get("eval_count")}
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / f"vision_{payload.lab}_{int(time.time())}.json"
    target.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    return {**record, "record_file": target.name}


@app.post("/api/generate/image")
def generate_image_api(payload: ImageGenerationPayload):
    if not (IMAGE_MODEL_DIR / "config.json").exists():
        raise HTTPException(status_code=503, detail="Janus-Pro-1B 未下载，请先运行下载扩展生成模型.ps1")
    stamp = f"{int(time.time())}_{uuid.uuid4().hex[:6]}"
    image_file = OUTPUT_DIR / f"generated_image_{stamp}.png"
    result_file = OUTPUT_DIR / f"generated_image_{stamp}.json"
    unload_vision_model()
    result = run_generation_script(
        "generate_image.py",
        ["--model", str(IMAGE_MODEL_DIR), "--prompt", payload.prompt,
         "--output", str(image_file), "--seed", str(payload.seed)],
        result_file,
        timeout=900,
    )
    return {**result, "asset_url": f"/outputs/{image_file.name}", "record_file": result_file.name}


@app.post("/api/generate/speech")
def generate_speech_api(payload: SpeechGenerationPayload):
    if not PIPER_MODEL.exists() or not Path(f"{PIPER_MODEL}.json").exists():
        raise HTTPException(status_code=503, detail="Piper 中文声音未下载，请先运行下载扩展生成模型.ps1")
    stamp = f"{int(time.time())}_{uuid.uuid4().hex[:6]}"
    audio_file = OUTPUT_DIR / f"generated_speech_{stamp}.wav"
    result_file = OUTPUT_DIR / f"generated_speech_{stamp}.json"
    result = run_generation_script(
        "generate_speech.py",
        ["--model", str(PIPER_MODEL), "--text", payload.text,
         "--output", str(audio_file), "--length-scale", str(payload.length_scale)],
        result_file,
        timeout=180,
    )
    return {**result, "asset_url": f"/outputs/{audio_file.name}", "record_file": result_file.name}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=7860)
    args = parser.parse_args()
    uvicorn.run(app, host="127.0.0.1", port=args.port, log_level="info")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
