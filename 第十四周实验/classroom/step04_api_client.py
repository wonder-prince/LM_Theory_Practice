# 教学说明：本文件用于调用第十四周 Agent API，并保存结构化响应。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""调用第十四周 Agent API，并保存结构化响应。"""

from __future__ import annotations

import argparse
import requests

from course_paths import AGENT_API_URL, OUTPUT_DIR, write_json
from step03_framework_demo import PROJECT_BACKGROUND, TASK


# 代码块一：同一个微型项目的三种自然语言提问，用于验证 API 不是固定口令。
# 每个请求都会由服务端恢复初始版本，因此可以连续运行，不需要重跑 Step 02。
API_CASES = [
    TASK,
    (
        "顾客购买2件单价100元的商品并享受九折优惠，应付180元，程序却算出220元。"
        "请检查项目、定位原因并修复，最后用全部测试确认结果。"
    ),
    (
        "当前价格计算项目的九折结算结果高于原价。请找出问题所在，"
        "完成必要修改，并验证其他计算场景没有被破坏。"
    ),
]


def invoke_case(question: str, framework: str, case_number: int | None = None) -> dict:
    """发送一次独立请求，并打印可核对的完整执行过程。"""
    response = requests.post(
        AGENT_API_URL,
        json={"message": question, "reset_project": True, "framework": framework},
        timeout=180,
    )
    response.raise_for_status()
    payload = response.json()
    suffix = f"_case{case_number}" if case_number is not None else ""
    output_path = OUTPUT_DIR / f"step04_agent_api_{framework}{suffix}.json"
    write_json(output_path, {"url": AGENT_API_URL, "request": question, "response": payload})
    tool_labels = {
        "run_project_tests": "运行测试",
        "read_project_file": "读取代码",
        "replace_project_text": "最小修改",
    }
    print(f"\n学生：{question}")
    print(f"框架：{payload['framework']}")
    print("工具：" + " -> ".join(tool_labels.get(name, name) for name in payload["tools_used"]))
    # API 返回的是服务端已经完成的操作轨迹，客户端只负责把它显示出来。
    print("智能体实际操作记录（完成后汇总）：")
    for line in payload.get("process", []):
        print("  " + line)
    print(f"智能体：{payload['answer']}")
    print(f"状态：{payload['status']} | 工作流阶段数={payload['steps']}")
    print(f"Saved: {output_path.relative_to(output_path.parent.parent)}")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--framework", choices=["langchain", "langgraph"], default="langgraph")
    question_group = parser.add_mutually_exclusive_group()
    question_group.add_argument("--question", help="通过API发送给智能体的问题")
    question_group.add_argument("--interactive", action="store_true", help="在终端输入问题")
    question_group.add_argument("--demo-all", action="store_true", help="连续运行三种自然语言案例")
    args = parser.parse_args()
    if args.demo_all:
        results = [
            invoke_case(question, args.framework, index)
            for index, question in enumerate(API_CASES, start=1)
        ]
        if not all(item["success"] for item in results):
            raise SystemExit(1)
        print("\nPASS step04 agent API demo-all")
        return
    if args.interactive:
        print("项目背景：" + PROJECT_BACKGROUND)
        print("默认任务：" + TASK)
        question = input("请输入要通过API发送的问题> ").strip()
    else:
        question = args.question or TASK
    if not question:
        question = TASK
    payload = invoke_case(question, args.framework)
    if not payload["success"]:
        raise SystemExit(1)
    print("PASS step04 agent API")


if __name__ == "__main__":
    main()
