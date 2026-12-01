# 教学说明：本文件用于在启动 DeepSeek Harness 前检查 Node、模型 API 和配置方向。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""在启动 DeepSeek Harness 前检查 Node、模型 API 和配置方向。"""

from __future__ import annotations

import re
import shutil
import subprocess
import os
from pathlib import Path

import requests

from course_paths import API_KEY, MODEL_BASE_URL, MODEL_NAME, OUTPUT_DIR, write_json
from llm_client import OpenAICompatibleModel


def node_version() -> tuple[str | None, tuple[int, int, int] | None]:
    configured = os.environ.get("WEEK14_NODE_EXE")
    executable = configured if configured else shutil.which("node")
    if not executable:
        return None, None
    if configured and not Path(configured).is_file():
        return None, None
    output = subprocess.check_output(
        [executable, "--version"], text=True, timeout=10
    ).strip()
    match = re.match(r"v(\d+)\.(\d+)\.(\d+)", output)
    parsed = tuple(int(match.group(index)) for index in range(1, 4)) if match else None
    return output, parsed


def node_is_supported(version: tuple[int, int, int] | None) -> bool:
    """按课堂固定的 Harness 版本检查已验证的 Node.js 版本范围。"""
    if version is None:
        return False
    major, minor, _ = version
    return (major == 22 and minor >= 19) or major > 24 or (major == 24 and minor >= 2)


def model_context_window() -> int | None:
    """读取vLLM模型卡中的上下文上限；LoRA条目为空时继续读取其基础模型。"""
    response = requests.get(
        f"{MODEL_BASE_URL}/models",
        headers={"Authorization": f"Bearer {API_KEY}"},
        timeout=15,
    )
    response.raise_for_status()
    items = [item for item in response.json().get("data", []) if isinstance(item, dict)]

    # 1. 先读取课堂LoRA模型自身的限制；部分vLLM版本会在这一项返回null。
    target = next((item for item in items if item.get("id") == MODEL_NAME), None)
    if target:
        value = target.get("max_model_len") or target.get("context_window")
        if isinstance(value, (int, float)):
            return int(value)

    # 2. LoRA模型与基础模型共享服务端上下文，因此按照parent继续查找基础模型。
    parent_id = target.get("parent") if target else None
    if parent_id:
        parent = next((item for item in items if item.get("id") == parent_id), None)
        if parent:
            value = parent.get("max_model_len") or parent.get("context_window")
            if isinstance(value, (int, float)):
                return int(value)
    return None


def main() -> None:
    version, parsed_version = node_version()
    problems = []
    if not node_is_supported(parsed_version):
        problems.append("DeepSeek Harness 课堂环境建议使用 Node.js 22.19+（22系列）或 24.2+")
    models = []
    context_window = None
    try:
        models = OpenAICompatibleModel(
            MODEL_BASE_URL, MODEL_NAME, API_KEY
        ).list_models()
        if MODEL_NAME not in models:
            problems.append(f"模型列表中没有 {MODEL_NAME}")
        context_window = model_context_window()
        if context_window is not None and context_window < 8192:
            problems.append(
                f"当前模型上下文只有 {context_window}，"
                "请在WSL中使用step05_start_harness_model.sh重启模型服务"
            )
    except Exception as exc:
        problems.append(f"原始模型 API 不可用：{type(exc).__name__}: {exc}")
    result = {
        "node": version,
        "node_version": list(parsed_version) if parsed_version else None,
        "model_base_url": MODEL_BASE_URL,
        "model_name": MODEL_NAME,
        "model_context_window": context_window,
        "available_models": models,
        "harness_web_url": "http://127.0.0.1:3080",
        "provider_fields": {
            "provider_id": "course-local",
            "base_url": MODEL_BASE_URL,
            "protocol": "openai-completions",
            "api_key": "EMPTY",
            "model_id": MODEL_NAME,
            "context_window": 8192,
            "max_output_tokens": 256,
            "input_types": ["text"],
            "agent_preset": "minimal",
        },
        "problems": problems,
    }
    output_path = OUTPUT_DIR / "step05_harness_setup.json"
    write_json(output_path, result)
    print(f"Node.js: {version or 'not found'}")
    print(f"Raw model API: {MODEL_BASE_URL} | model={MODEL_NAME}")
    print(f"Model context: {context_window or 'unknown'}")
    print("Harness UI: http://127.0.0.1:3080")
    if problems:
        for problem in problems:
            print(f"PROBLEM: {problem}")
        raise SystemExit(1)
    print(f"Available models: {', '.join(models)}")
    print(f"Saved: {output_path.relative_to(output_path.parent.parent)}")
    print("PASS step05 harness prerequisites")


if __name__ == "__main__":
    main()
