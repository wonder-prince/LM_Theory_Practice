# ============================================================
# 文件作用：一次检查 Python、依赖库、模型服务和网络搜索环境。
# 只有四项都通过，后续 ReAct 与 MCP 实验才继续运行。
# ============================================================

from __future__ import annotations

import importlib.metadata
import os
import platform
import sys

import requests

from course_paths import save_json
from tool_functions import web_search


# 代码块一：读取已安装依赖版本；未安装时返回清楚的状态文字。
def package_version(name: str) -> str:
    try:
        return importlib.metadata.version(name)
    except importlib.metadata.PackageNotFoundError:
        return "not-installed"


# 代码块二：检查第十周模型接口和实时网络搜索，并保存核验结果。
def main() -> None:
    base_url = os.getenv("OPENAI_COMPATIBLE_BASE_URL", "http://127.0.0.1:8000/v1").rstrip("/")
    endpoint = f"{base_url}/models"
    expected_model = os.getenv("OPENAI_COMPATIBLE_MODEL", "learning-companion")
    model_api = {"ok": False, "endpoint": endpoint, "models": [], "expected_model": expected_model}
    try:
        response = requests.get(endpoint, timeout=5)
        response.raise_for_status()
        model_api["models"] = [item.get("id", "") for item in response.json().get("data", [])]
        model_api["ok"] = expected_model in model_api["models"]
        if not model_api["ok"]:
            model_api["error"] = f"模型列表中未找到 {expected_model}"
    except (requests.RequestException, ValueError) as exc:
        model_api["error"] = str(exc)

    search = web_search("Transformer 模型", limit=1)
    report = {
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "executable": sys.executable,
        "packages": {"requests": package_version("requests"), "mcp": package_version("mcp")},
        "model_api": model_api,
        "network_search": {
            "ok": search.get("ok", False),
            "provider": search.get("provider", ""),
            "result_count": search.get("result_count", 0),
            "error": search.get("error", ""),
        },
    }
    path = save_json("step01_environment.json", report)
    print(f"Python: {report['python']} | {report['platform']}")
    print(
        "Packages: "
        f"requests={report['packages']['requests']} | mcp={report['packages']['mcp']}"
    )
    print(f"Model API: {endpoint}")
    print("Models: " + ", ".join(model_api["models"]))
    print(
        "Network search: "
        f"{report['network_search']['provider']} | results={report['network_search']['result_count']}"
    )
    print(f"Saved: {path.relative_to(path.parent.parent)}")
    if package_version("mcp") != "2.1.1" or not model_api["ok"] or not search.get("ok"):
        raise SystemExit("环境核验未全部通过")
    print("PASS step01 environment")


if __name__ == "__main__":
    main()
