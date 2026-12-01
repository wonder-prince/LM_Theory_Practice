# 教学说明：本文件用于用相同模型比较两种编排层的结果与运行耗时。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""用相同模型比较两种编排层的结果与运行耗时。"""

from __future__ import annotations

import argparse
from time import perf_counter

from course_paths import API_KEY, MODEL_BASE_URL, MODEL_NAME, OUTPUT_DIR, PROJECT_DIR, write_json
from llm_client import OpenAICompatibleModel, ScriptedModel
from project_tools import ProjectTools
from reset_sample_project import reset_project
from step03_framework_demo import TASK
from workflow_runner import run_workflow


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--backend", choices=["live", "scripted"], default="scripted")
    args = parser.parse_args()
    results = []
    for framework in ("langchain", "langgraph"):
        reset_project()
        model = OpenAICompatibleModel(MODEL_BASE_URL, MODEL_NAME, API_KEY) if args.backend == "live" else ScriptedModel()
        started = perf_counter()
        result = run_workflow(framework, model, ProjectTools(PROJECT_DIR), TASK, max_steps=8)
        elapsed_ms = round((perf_counter() - started) * 1000, 3)
        tools_used = [item["tool"] for item in result["history"] if item.get("kind") == "observation"]
        item = {"framework": framework, "status": result["status"], "steps": result["step"], "tools_used": tools_used, "elapsed_ms": elapsed_ms}
        results.append(item)
        display_name = "LangChain" if framework == "langchain" else "LangGraph"
        print(f"{display_name}: {item['status']} | steps={item['steps']}")
    same_result = results[0]["status"] == results[1]["status"] == "completed" and results[0]["steps"] == results[1]["steps"] and results[0]["tools_used"] == results[1]["tools_used"]
    write_json(OUTPUT_DIR / f"step03_framework_comparison_{args.backend}.json", {"backend": args.backend, "same_business_result": same_result, "results": results, "note": "毫秒值只表示本次本机运行，不用于判断框架优劣。"})
    print("Tool sequence: identical" if same_result else "Tool sequence: different")
    if not same_result:
        raise SystemExit(1)
    print("Saved: outputs\\step03_framework_comparison_scripted.json")
    print("PASS step03 framework comparison")


if __name__ == "__main__":
    main()
