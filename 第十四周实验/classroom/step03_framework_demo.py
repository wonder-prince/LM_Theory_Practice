# 教学说明：本文件用于选择 LangChain 或 LangGraph 运行同一个多步修复任务。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""选择 LangChain 或 LangGraph 运行同一个多步修复任务。"""

from __future__ import annotations

import argparse

from course_paths import API_KEY, MODEL_BASE_URL, MODEL_NAME, OUTPUT_DIR, PROJECT_DIR, write_json
from llm_client import OpenAICompatibleModel, ScriptedModel
from project_scenario import DEFAULT_TASK, PROJECT_BACKGROUND, summarize_history
from project_tools import ProjectTools
from reset_sample_project import reset_project
from workflow_runner import run_workflow

TASK = DEFAULT_TASK


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--framework", choices=["langchain", "langgraph"], default="langgraph")
    parser.add_argument("--backend", choices=["live", "scripted"], default="live")
    question_group = parser.add_mutually_exclusive_group()
    question_group.add_argument("--question", help="交给智能体的项目任务")
    question_group.add_argument("--interactive", action="store_true", help="在终端输入项目任务")
    args = parser.parse_args()
    if args.interactive:
        print("项目背景：" + PROJECT_BACKGROUND)
        print("可以直接按回车使用下方默认任务，也可以在保留业务目标的前提下改写要求。")
        print("默认任务：" + TASK)
        task = input("请输入给智能体的任务> ").strip()
    else:
        task = args.question or TASK
    if not task:
        task = TASK
    reset_project()
    model = OpenAICompatibleModel(MODEL_BASE_URL, MODEL_NAME, API_KEY) if args.backend == "live" else ScriptedModel()
    result = run_workflow(args.framework, model, ProjectTools(PROJECT_DIR), task, max_steps=8)
    payload = {"framework": args.framework, "backend": args.backend, "model_base_url": MODEL_BASE_URL if args.backend == "live" else None, "model_name": MODEL_NAME if args.backend == "live" else "ScriptedModel", "task": task, "status": result["status"], "steps": result["step"], "answer": result["answer"], "history": result["history"]}
    output_path = OUTPUT_DIR / f"step03_{args.framework}_{args.backend}.json"
    write_json(output_path, payload)
    patch = next((item["patch"] for item in result["history"] if item["kind"] == "model_patch"), {})
    print(f"\n学生：{task}")
    print(f"框架：{args.framework} | 模型：{args.backend}")
    # 这里展示的是程序已经完成的工具操作记录，不是要求学生再次手动执行。
    print("智能体实际操作记录（完成后汇总）：")
    for line in summarize_history(result["history"]):
        print("  " + line)
    print(f"智能体：{result['answer']}")
    print(f"状态：{result['status']} | 工作流阶段数={result['step']}")
    print(f"Saved: {output_path.relative_to(output_path.parent.parent)}")
    if result["status"] != "completed":
        raise SystemExit(1)
    print(f"PASS step03 {args.framework} {args.backend}")


if __name__ == "__main__":
    main()
