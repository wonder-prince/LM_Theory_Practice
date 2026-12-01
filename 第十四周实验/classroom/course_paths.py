# 教学说明：本文件用于第十四周各脚本共用的路径、模型接口配置和 JSON 写入函数。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""第十四周各脚本共用的路径、模型接口配置和 JSON 写入函数。"""

from __future__ import annotations

import json
import os
from pathlib import Path


WEEK_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = WEEK_DIR / "outputs"
PROJECT_DIR = WEEK_DIR / "sample_project"
FIXTURE_DIR = WEEK_DIR / "fixtures"

MODEL_BASE_URL = os.environ.get(
    "WEEK14_MODEL_BASE_URL", "http://127.0.0.1:8000/v1"
).rstrip("/")
MODEL_NAME = os.environ.get("WEEK14_MODEL_NAME", "learning-companion")
API_KEY = os.environ.get("WEEK14_API_KEY", "local-key")
AGENT_API_URL = os.environ.get(
    "WEEK14_AGENT_API_URL", "http://127.0.0.1:8010/agent/invoke"
)


def write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
    )

