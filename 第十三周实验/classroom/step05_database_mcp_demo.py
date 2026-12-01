# ============================================================
# 文件作用：验证数据库 MCP 工具，并让 ReAct 用自然语言查询项目资料。
# 程序先做直接工具调用，再选择是否连接模型完成完整对话。
# ============================================================

from __future__ import annotations

import argparse
import asyncio
from pathlib import Path

from course_paths import save_json
from database_tools import DATABASE_PATH, initialize_sample_database
from llm_client import create_llm_from_env
from mcp_client import MCPToolProvider
from react_agent import run_react


QUESTION = (
    "看一下方向为‘学习伴侣’且状态为‘进行中’的编号最小项目的具体信息，"
    "包括项目名称、负责人和下一里程碑。"
)


# ============================================================
# 代码块一：先筛选符合条件的项目，再读取编号最小项目的完整详情
# 同一组 MCP 工具随后交给 ReAct，使学生可以用普通语言提问。
# ============================================================
async def main(questions: list[str], skip_react: bool = False) -> None:
    database_path = initialize_sample_database()
    server_path = Path(__file__).with_name("database_mcp_server.py")
    async with MCPToolProvider(server_path) as tools:
        catalog = await tools.list_tools()
        search = await tools.call_tool(
            "search_projects",
            {"direction": "学习伴侣", "status": "进行中", "limit": 5},
        )
        first_id = search["projects"][0]["project_id"]
        detail = await tools.call_tool("get_project_detail", {"project_id": first_id})
        react_results = []
        if not skip_react:
            llm = create_llm_from_env()
            for question in questions:
                result = await run_react(question, llm, tools)
                react_results.append(result)
                used_tools = [
                    item.get("action", {}).get("tool")
                    for item in result.trace
                    if item.get("action", {}).get("type") == "tool"
                    and item.get("observation", {}).get("ok") is True
                ]
                print(f"\n学生：{question}")
                print("工具：" + (" -> ".join(tool for tool in used_tools if tool) or "未调用工具"))
                print(f"智能体：{result.answer}")

    report = {
        "database": str(database_path),
        "discovered_tools": catalog,
        "direct_mcp_calls": {"search_projects": search, "get_project_detail": detail},
        "react_via_mcp": None if not react_results else react_results[0].to_dict(),
        "conversations": [item.to_dict() for item in react_results],
    }
    path = save_json("step05_database_mcp_demo.json", report)
    print("MCP tools: " + ", ".join(tool["name"] for tool in catalog))
    print(f"Database: {DATABASE_PATH.relative_to(DATABASE_PATH.parents[1])}")
    print(f"Search: {search['count']} projects")
    project = detail["project"]
    print(f"项目名称：{project['name']}")
    print(f"负责人：{project['owner']}")
    print(f"下一里程碑：{project['next_milestone']}")
    print(f"Saved: {path.relative_to(path.parent.parent)}")
    assert {tool["name"] for tool in catalog} == {"search_projects", "get_project_detail"}
    assert search["count"] == 3
    assert detail["project"]["name"] == "Python 学习答疑助手"
    if react_results:
        assert all(item.status == "completed" for item in react_results)
    print("PASS step05 database MCP demo")


if __name__ == "__main__":
    # 代码块二：支持只检查工具链路、单次提问和连续交互。
    parser = argparse.ArgumentParser(description="第十三周SQLite数据库MCP扩展实验")
    parser.add_argument("--skip-react", action="store_true", help="只检查数据库和MCP，不连接模型服务")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--question", action="append", help="可重复提供多个数据库问题")
    group.add_argument("--interactive", action="store_true", help="连续输入问题，输入exit结束")
    args = parser.parse_args()
    if args.interactive and not args.skip_react:
        selected = []
        while True:
            value = input("数据库问题> ").strip()
            if value.lower() in {"exit", "quit", "q"}:
                break
            if value:
                selected.append(value)
        if not selected:
            selected = [QUESTION]
    else:
        selected = args.question or [QUESTION]
    asyncio.run(main(selected, skip_react=args.skip_react))
