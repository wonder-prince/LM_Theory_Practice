# ============================================================
# 文件作用：统一定位第十三周目录，并把运行结果保存为 UTF-8 JSON。
# 其他脚本都复用这里的路径，避免依赖学生当前所在的终端目录。
# ============================================================

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


WEEK_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = WEEK_DIR / "outputs"


# 代码块：自动创建 outputs 目录，并使用中文可读的缩进格式保存结果。
def save_json(filename: str, data: Any) -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / filename
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return path
