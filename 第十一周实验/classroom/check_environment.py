# 教学说明：本文件用于检查 Ollama、视觉模型、GPU、内存和磁盘，并保存环境报告。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""检查 Ollama、视觉模型、GPU、内存和磁盘，并保存环境报告。"""
from __future__ import annotations
import json
import shutil
import subprocess
import urllib.request
from pathlib import Path
import psutil

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "outputs" / "environment.json"
MODEL = "qwen2.5vl:3b-q4_K_M"

def is_accessible_file(path: str) -> bool:
    """检查可执行文件是否存在；权限受限时按不可用处理，而不是让环境检查崩溃。"""
    try:
        return Path(path).is_file()
    except OSError:
        return False

def main() -> int:
    ollama = shutil.which("ollama") or str(Path.home() / "AppData/Local/Programs/Ollama/ollama.exe")
    online, models = False, []
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=3) as response:
            models = [item.get("name", "") for item in json.load(response).get("models", [])]
            online = True
    except Exception:
        pass
    gpu = ""
    try:
        gpu = subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"],
                             capture_output=True, text=True, timeout=3, check=False).stdout.strip()
    except Exception:
        pass
    disk = shutil.disk_usage(ROOT)
    ollama_location = ollama if is_accessible_file(ollama) else ("Ollama API 可访问" if online else None)
    report = {"ollama": ollama_location, "ollama_online": online,
              "model": MODEL, "model_ready": MODEL in models, "installed_models": models,
              "gpu": gpu or None, "ram_gib": round(psutil.virtual_memory().total / 1024**3, 2),
              "disk_free_gib": round(disk.free / 1024**3, 2),
              "note": "视频通过抽帧转成多图；模型不处理音轨。"}
    report["problems"] = (["未安装 Ollama"] if not report["ollama"] else []) + \
        (["Ollama 服务未启动"] if report["ollama"] and not online else []) + \
        ([f"未下载 {MODEL}"] if online and not report["model_ready"] else [])
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if not report["problems"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
