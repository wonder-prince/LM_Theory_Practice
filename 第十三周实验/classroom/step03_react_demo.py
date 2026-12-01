# ============================================================
# 文件作用：使用本地工具运行 ReAct 标准案例或学生自定义问题。
# 程序显示对话摘要，并把每一轮动作和 Observation 保存到 outputs。
# ============================================================

from __future__ import annotations

import asyncio
import argparse
import json

from course_paths import save_json
from llm_client import create_llm_from_env
from react_agent import DirectToolProvider, run_react


# 代码块一：三个标准问题依次验证计算、搜索和“先搜索再计算”。
QUESTIONS = [
    "请算出：(125×36)+√81。",
    "查一下Transformer模型的相关资料，给出一个条目标题和来源链接。",
    "《Attention Is All You Need》是哪一年发表的？到2026年相隔多少年？请给出来源链接。",
]


# ============================================================
# 代码块二：逐题运行 ReAct，打印可读结果并检查任务是否完成
# 工具轨迹保存在 JSON 中，终端不重复输出冗长的原始数据。
# ============================================================
async def run_questions(questions: list[str], output_name: str, verify_presets: bool) -> None:
    llm = create_llm_from_env()
    tools = DirectToolProvider()
    results = []
    for question in questions:
        result = await run_react(question, llm, tools)
        results.append(result.to_dict())
        used_tools = [
            item.get("action", {}).get("tool")
            for item in result.trace
            if item.get("action", {}).get("type") == "tool"
            and item.get("observation", {}).get("ok") is True
        ]
        print(f"\n学生：{question}")
        print("工具：" + (" -> ".join(tool for tool in used_tools if tool) or "未调用工具"))
        print(f"智能体：{result.answer}")
        print(f"状态：{result.status} | steps={result.steps}")
    path = save_json(output_name, results)
    print(f"Saved: {path.relative_to(path.parent.parent)}")
    incomplete = [
        f"{item['question']}（状态：{item['status']}）"
        for item in results
        if item["status"] != "completed"
    ]
    if incomplete:
        raise SystemExit(
            "以下问题没有在限定步骤内完成："
            + "；".join(incomplete)
            + "。这表示脚本的完成检查未通过，并非Python程序崩溃；"
            "请查看outputs\\step03_react_custom.json中的轨迹定位失败步骤。"
        )
    if not verify_presets:
        print("自定义问题已完成；请打开轨迹 JSON 检查工具选择和 Observation。")
        return
    expected = [
        {"calculator"},
        {"web_search"},
        {"web_search", "calculator"},
    ]
    for item, required in zip(results, expected):
        called = {
            trace["action"]["tool"]
            for trace in item["trace"]
            if trace.get("action", {}).get("type") == "tool"
        }
        if not required.issubset(called):
            raise SystemExit(f"工具调用不完整：需要{required}，实际{called}")
    final_answer = results[2]["answer"]
    if not all(fragment in final_answer for fragment in ("2017", "9", "http")):
        raise SystemExit(f"多步案例答案未通过事实核验：{final_answer}")
    print("PASS step03 react demo")


# 代码块三：支持默认案例、命令行问题和连续交互三种运行方式。
async def main() -> None:
    parser = argparse.ArgumentParser(description="运行第十三周 ReAct 示例或学生自定义问题")
    parser.add_argument(
        "--question",
        action="append",
        help="运行自定义问题；参数可重复填写。未填写时运行三个标准案例。",
    )
    parser.add_argument(
        "--interactive",
        action="store_true",
        help="进入交互提问模式，输入 exit 结束。",
    )
    args = parser.parse_args()

    if args.interactive:
        custom_questions: list[str] = []
        print("请输入希望智能体完成的问题；输入 exit 结束并开始运行。")
        while True:
            question = input("问题> ").strip()
            if question.lower() in {"exit", "quit", "q"}:
                break
            if question:
                custom_questions.append(question)
        if not custom_questions:
            raise SystemExit("没有输入问题")
        await run_questions(custom_questions, "step03_react_custom.json", False)
        return

    if args.question:
        await run_questions(args.question, "step03_react_custom.json", False)
        return

    await run_questions(QUESTIONS, "step03_react_demo.json", True)


if __name__ == "__main__":
    asyncio.run(main())
