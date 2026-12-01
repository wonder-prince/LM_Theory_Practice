# 教学说明：本文件用于检查 Python、LangChain Core、LangGraph 与自部署模型 API。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""检查 Python、LangChain Core、LangGraph 与自部署模型 API。"""

from __future__ import annotations

import platform
import sys

import fastapi
import langchain_core
import langgraph
import requests
import uvicorn

from course_paths import API_KEY, MODEL_BASE_URL, MODEL_NAME, OUTPUT_DIR, write_json
from llm_client import OpenAICompatibleModel


def main() -> None:
    result = {
        "python": platform.python_version(),
        "packages": {
            "requests": requests.__version__,
            "fastapi": fastapi.__version__,
            "uvicorn": uvicorn.__version__,
            "langchain_core": getattr(langchain_core, "__version__", "installed"),
            "langgraph": getattr(langgraph, "__version__", "installed"),
        },
        "model_base_url": MODEL_BASE_URL,
        "model_name": MODEL_NAME,
        "models": [],
        "problems": [],
    }
    if sys.version_info < (3, 10):
        result["problems"].append("Python 需要 3.10 或更高版本")
    try:
        result["models"] = OpenAICompatibleModel(
            MODEL_BASE_URL, MODEL_NAME, API_KEY
        ).list_models()
        if MODEL_NAME not in result["models"]:
            result["problems"].append(
                f"/models 中没有配置的模型 {MODEL_NAME}"
            )
    except Exception as exc:
        result["problems"].append(f"模型 API 不可用：{type(exc).__name__}: {exc}")
    output_path = OUTPUT_DIR / "step01_environment.json"
    write_json(output_path, result)
    print(f"Python: {result['python']}")
    print(f"Frameworks: LangChain Core {result['packages']['langchain_core']} | LangGraph {result['packages']['langgraph']}")
    print(f"Model API: {MODEL_BASE_URL} | model={MODEL_NAME}")
    if result["problems"]:
        for problem in result["problems"]:
            print(f"PROBLEM: {problem}")
        raise SystemExit(1)
    print(f"Available models: {', '.join(result['models'])}")
    print(f"Saved: {output_path.relative_to(output_path.parent.parent)}")
    print("PASS step01 environment")


if __name__ == "__main__":
    main()
