# ============================================================
# 文件作用：把 Step 03 的 ReAct 工具来源切换为 MCP 服务器。
# 学生问题和智能体循环不变，变化的是工具发现与调用的通信路径。
# ============================================================

from __future__ import annotations

import asyncio
import argparse
import json
from pathlib import Path

from course_paths import save_json
from llm_client import create_llm_from_env
from mcp_client import MCPToolProvider
from react_agent import run_react


QUESTION = "《Attention Is All You Need》是哪一年发表的？到2026年相隔多少年？请给出来源链接。"


# ============================================================
# 代码块一：连接服务器、发现工具、直接试调用，再运行 ReAct 对话
# 直接试调用用于确认 MCP 链路本身正常，ReAct 对话用于确认完整流程正常。
# ============================================================
async def main(questions: list[str], verify_default: bool) -> None:
    server_path = Path(__file__).with_name("mcp_server.py")
    failure = None
    async with MCPToolProvider(server_path) as tools:
        catalog = await tools.list_tools()
        calculator = await tools.call_tool("calculator", {"expression": "(125 * 36) + sqrt(81)"})
        search = await tools.call_tool("web_search", {"query": "Transformer 模型", "limit": 2})
        results = []
        llm = create_llm_from_env()
        for question in questions:
            try:
                result = await run_react(question, llm, tools)
            except Exception as exc:
                failure = f"{type(exc).__name__}: {exc}"
                break
            results.append(result)
            used_tools = [
                item.get("action", {}).get("tool")
                for item in result.trace
                if item.get("action", {}).get("type") == "tool"
                and item.get("observation", {}).get("ok") is True
            ]
            print(f"\n学生：{question}")
            print("工具：" + (" -> ".join(tool for tool in used_tools if tool) or "未调用工具"))
            print(f"智能体：{result.answer}")

    if failure:
        raise SystemExit(f"MCP智能体调用失败：{failure}")

    report = {
        "transport": "stdio",
        "server": "week13-tools",
        "discovered_tools": catalog,
        "direct_mcp_calls": {"calculator": calculator, "web_search": search},
        "react_via_mcp": results[0].to_dict(),
        "conversations": [item.to_dict() for item in results],
    }
    path = save_json("step04_mcp_demo.json", report)
    print("MCP transport: stdio")
    print("MCP server: classroom\\mcp_server.py")
    print("MCP tool discovery: " + ", ".join(tool["name"] for tool in catalog))
    print("ReAct tool provider: MCPToolProvider")
    print(f"Calculator: (125 * 36) + sqrt(81) = {calculator.get('result')}")
    print(f"Web search: Transformer 模型 | results={search.get('result_count', 0)}")
    print(f"Saved: {path.relative_to(path.parent.parent)}")
    if {tool["name"] for tool in catalog} != {"calculator", "web_search"}:
        raise SystemExit("MCP工具目录不完整")
    if calculator.get("result") != "4509" or search.get("ok") is not True:
        raise SystemExit("MCP工具直接调用验证失败")
    incomplete = [item.question for item in results if item.status != "completed"]
    if incomplete:
        raise SystemExit("以下问题未完成：" + "；".join(incomplete))
    if verify_default and not all(fragment in results[0].answer for fragment in ("2017", "9", "http")):
        raise SystemExit("默认多步问题的答案未通过事实核验")
    print("PASS step04 mcp demo")


if __name__ == "__main__":
    # 代码块二：允许学生使用默认问题、单个问题或连续交互。
    parser = argparse.ArgumentParser(description="通过MCP工具运行ReAct对话")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--question", action="append", help="可重复提供多个问题")
    group.add_argument("--interactive", action="store_true", help="连续输入问题，输入exit结束")
    args = parser.parse_args()
    if args.interactive:
        selected = []
        while True:
            value = input("问题> ").strip()
            if value.lower() in {"exit", "quit", "q"}:
                break
            if value:
                selected.append(value)
        if not selected:
            selected = [QUESTION]
    else:
        selected = args.question or [QUESTION]
    asyncio.run(main(selected, verify_default=not args.question and not args.interactive))
