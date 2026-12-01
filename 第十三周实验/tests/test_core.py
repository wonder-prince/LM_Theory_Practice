# ============================================================
# 文件作用：自动验证计算器、动作解析、ReAct、多工具流程和只读数据库。
# 测试使用固定响应代替真实模型，重点检查程序逻辑是否稳定、可重复。
# ============================================================

from __future__ import annotations

import asyncio
import json
import sys
import unittest
from pathlib import Path


CLASSROOM = Path(__file__).resolve().parents[1] / "classroom"
sys.path.insert(0, str(CLASSROOM))

from llm_client import ScriptedLLM
from database_tools import get_project_detail, initialize_sample_database, search_projects
from react_agent import DirectToolProvider, parse_action, run_react
from tool_functions import safe_calculator


class CoreTests(unittest.TestCase):
    # 代码块一：准备统一样例数据库，并验证基础工具与 JSON 动作解析。
    @classmethod
    def setUpClass(cls) -> None:
        initialize_sample_database()

    def test_safe_calculator(self) -> None:
        self.assertEqual(safe_calculator("(125*36)+sqrt(81)")["result"], "4509")
        self.assertFalse(safe_calculator("__import__('os')")["ok"])
        self.assertFalse(safe_calculator("1/0")["ok"])

    def test_parse_action(self) -> None:
        action = parse_action('{"type":"tool","tool":"calculator","arguments":{"expression":"2+3"}}')
        self.assertEqual(action["tool"], "calculator")
        compact = parse_action('{"type":"calculator","expression":"2+3"}')
        self.assertEqual(compact, {"type": "tool", "tool": "calculator", "arguments": {"expression": "2+3"}, "reason": ""})
        repaired = parse_action(
            '{“type”:“tool”,“tool”:“math”,“argument”:{“expr”:“2+3”}}'
        )
        self.assertEqual(repaired["tool"], "calculator")
        self.assertEqual(repaired["arguments"]["expression"], "2+3")
        malformed_final = parse_action(
            '{"type":"final","answer":"{"ok":true,"result":"5"}}'
        )
        self.assertEqual(malformed_final["answer"], "计算结果为5。")
        duplicate = parse_action(
            '{"type":"tool","tool":"web_search","arguments":{"query":"论文"},'
            '"tool":"calculator","arguments":{"expression":"1+1"}}'
        )
        self.assertEqual(duplicate["tool"], "web_search")
        self.assertEqual(duplicate["arguments"]["query"], "论文")
        input_alias = parse_action(
            '{"type":"tool","tool":"calculator","arguments":{"input":"2+3"}}'
        )
        self.assertEqual(input_alias["arguments"]["expression"], "2+3")
        chinese_alias = parse_action(
            '{"type":"tool","tool":"数学运算/除法/计算器","arguments":{"expression":"12345/37"}}'
        )
        self.assertEqual(chinese_alias["tool"], "calculator")
        compact_search = parse_action('{"type":"search","query":"Python语言"}')
        self.assertEqual(compact_search["tool"], "web_search")
        self.assertEqual(compact_search["arguments"]["query"], "Python语言")
        with self.assertRaises(ValueError):
            parse_action('{"type":"unknown"}')

    def test_scripted_react_single_tool(self) -> None:
        # 代码块二：验证单工具任务以及小模型输出异常时的安全修复。
        llm = ScriptedLLM(
            [
                json.dumps({"type": "tool", "tool": "calculator", "arguments": {"expression": "2+3"}}),
                json.dumps({"type": "final", "answer": "结果是5。"}, ensure_ascii=False),
            ]
        )
        result = asyncio.run(run_react("计算2+3", llm, DirectToolProvider()))
        self.assertEqual(result.status, "completed")
        self.assertEqual(result.steps, 2)
        self.assertEqual(result.trace[0]["observation"]["result"], "5")

    def test_small_model_repeat_uses_grounded_fallback(self) -> None:
        llm = ScriptedLLM(
            [
                '{"type":"tool","tool":"math","argument":{"expr":"2+3"}}',
                '{"type":"tool","tool":"calculator","arguments":{"expression":"2+3"}}',
            ]
        )
        result = asyncio.run(run_react("请算出2+3", llm, DirectToolProvider()))
        self.assertEqual(result.status, "completed")
        self.assertEqual(result.answer, "计算结果为5。")

    def test_malformed_model_output_repairs_explicit_arithmetic(self) -> None:
        llm = ScriptedLLM(["不是JSON", "仍然不是JSON"])
        result = asyncio.run(run_react("1+1？", llm, DirectToolProvider()))
        self.assertEqual(result.status, "completed")
        self.assertEqual(result.answer, "计算结果为2。")
        self.assertEqual(result.trace[0]["action"]["tool"], "calculator")

    def test_chinese_division_and_tool_alias(self) -> None:
        llm = ScriptedLLM(
            [
                '{"type":"tool","tool":"数学运算/除法/计算器","arguments":{"expression":"12345/37"}}',
                '{"type":"final","answer":"完成"}',
            ]
        )
        result = asyncio.run(
            run_react("12345除以37是多少", llm, DirectToolProvider())
        )
        self.assertEqual(result.status, "completed")
        self.assertEqual(result.trace[0]["action"]["tool"], "calculator")
        self.assertIn("333.648648649", result.answer)

    def test_malformed_model_output_repairs_explicit_search(self) -> None:
        class LocalTools(DirectToolProvider):
            async def call_tool(self, name, arguments):
                if name == "web_search":
                    return {
                        "ok": True,
                        "results": [
                            {
                                "title": "Python",
                                "snippet": "吉多·范罗苏姆于1991年首次发布 Python 0.9.0。",
                                "url": "https://zh.wikipedia.org/wiki/Python",
                            }
                        ],
                    }
                return await super().call_tool(name, arguments)

        llm = ScriptedLLM(["不是JSON", "仍然不是JSON"])
        result = asyncio.run(
            run_react(
                "Python语言最初是哪一年发布的？请给出来源",
                llm,
                LocalTools(),
            )
        )
        self.assertEqual(result.status, "completed")
        self.assertIn("1991", result.answer)
        self.assertIn("https://zh.wikipedia.org/wiki/Python", result.answer)

    def test_search_question_uses_entity_query(self) -> None:
        seen_queries = []

        class LocalTools(DirectToolProvider):
            async def call_tool(self, name, arguments):
                if name == "web_search":
                    seen_queries.append(arguments["query"])
                    return {
                        "ok": True,
                        "query": arguments["query"],
                        "results": [
                            {
                                "title": "Python",
                                "snippet": "Python第一版于1991年首次发布。",
                                "url": "https://zh.wikipedia.org/wiki/Python",
                            }
                        ],
                    }
                return await super().call_tool(name, arguments)

        llm = ScriptedLLM(["不是JSON", "仍然不是JSON"])
        result = asyncio.run(
            run_react("搜索Python语言的诞生年份并给出来源", llm, LocalTools())
        )
        self.assertEqual(seen_queries, ["Python"])
        self.assertIn("1991", result.answer)

    def test_scripted_react_multiple_tools(self) -> None:
        # 代码块三：验证搜索后计算、证据约束和多步自然语言问题。
        class LocalTools(DirectToolProvider):
            async def call_tool(self, name, arguments):
                if name == "web_search":
                    return {"ok": True, "results": [{"title": "论文", "snippet": "发表于2017年", "url": "https://example.test"}]}
                return await super().call_tool(name, arguments)

        llm = ScriptedLLM(
            [
                json.dumps({"type": "tool", "tool": "web_search", "arguments": {"query": "Transformer"}}),
                json.dumps({"type": "tool", "tool": "calculator", "arguments": {"expression": "2026-2017"}}),
                json.dumps({"type": "final", "answer": "发表于2017年，相差9年。"}, ensure_ascii=False),
            ]
        )
        result = asyncio.run(run_react("先搜索再计算", llm, LocalTools()))
        self.assertEqual(result.status, "completed")
        self.assertEqual([item["action"]["tool"] for item in result.trace[:2]], ["web_search", "calculator"])

    def test_natural_question_and_grounded_year_difference(self) -> None:
        seen_queries = []

        class LocalTools(DirectToolProvider):
            async def call_tool(self, name, arguments):
                if name == "web_search":
                    seen_queries.append(arguments["query"])
                    return {
                        "ok": True,
                        "query": arguments["query"],
                        "results": [
                            {
                                "title": "Attention Is All You Need",
                                "snippet": "《Attention Is All You Need》是2017年发表的研究论文。",
                                "url": "https://example.test/attention",
                            }
                        ],
                    }
                return await super().call_tool(name, arguments)

        question = "《Attention Is All You Need》是哪一年发表的？到2026年相隔多少年？请给出来源链接。"
        llm = ScriptedLLM(
            [
                '{"type":"tool","tool":"web_search","arguments":{"query":"错误搜索词"}}',
                '{"type":"tool","tool":"calculator","arguments":{"expression":"2026"}}',
                '{"type":"final","answer":"错误答案"}',
            ]
        )
        result = asyncio.run(run_react(question, llm, LocalTools()))
        self.assertEqual(seen_queries, ["Attention Is All You Need"])
        self.assertEqual(result.trace[1]["action"]["arguments"]["expression"], "2026-2017")
        self.assertIn("2017", result.answer)
        self.assertIn("9", result.answer)
        self.assertIn("https://example.test/attention", result.answer)

    def test_search_then_radius_calculation(self) -> None:
        class LocalTools(DirectToolProvider):
            async def call_tool(self, name, arguments):
                if name == "web_search":
                    return {
                        "ok": True,
                        "query": arguments["query"],
                        "results": [
                            {
                                "title": "月球",
                                "snippet": "月球的平均半径为1737.4千米。",
                                "url": "https://example.test/moon",
                            }
                        ],
                    }
                return await super().call_tool(name, arguments)

        llm = ScriptedLLM(
            [
                '{"type":"final","answer":"不知道"}',
                '{"type":"tool","tool":"calculator","arguments":{"expression":"1+1"}}',
                '{"type":"final","answer":"完成"}',
            ]
        )
        result = asyncio.run(
            run_react("月球平均半径是多少？它的直径约是多少？请给出来源", llm, LocalTools())
        )
        self.assertEqual(result.status, "completed")
        self.assertEqual(result.trace[1]["action"]["arguments"]["expression"], "1737.4*2")
        self.assertIn("3474.8", result.answer)
        self.assertIn("https://example.test/moon", result.answer)

    def test_radius_fact_can_come_from_nonfirst_search_result(self) -> None:
        class LocalTools(DirectToolProvider):
            async def call_tool(self, name, arguments):
                if name == "web_search":
                    return {
                        "ok": True,
                        "query": arguments["query"],
                        "results": [
                            {
                                "title": "月球軌道",
                                "snippet": "地球到月球的平均距离约为385000公里。",
                                "url": "https://example.test/orbit",
                            },
                            {
                                "title": "月球內部構造",
                                "snippet": "月球的平均半徑約為1,737.5公里。",
                                "url": "https://example.test/interior",
                            },
                        ],
                    }
                return await super().call_tool(name, arguments)

        llm = ScriptedLLM(["不是JSON", "不是JSON", "不是JSON"])
        result = asyncio.run(
            run_react("月球平均半径是多少？它的直径约是多少？请给出来源", llm, LocalTools())
        )
        self.assertEqual(result.status, "completed")
        self.assertEqual(result.trace[1]["action"]["arguments"]["expression"], "1737.5*2")
        self.assertIn("3475", result.answer)
        self.assertIn("https://example.test/interior", result.answer)

    def test_read_only_project_database(self) -> None:
        # 代码块四：验证数据库只能按受控字段查询，并可由 ReAct 连续调用。
        result = search_projects(direction="学习伴侣", status="进行中")
        self.assertEqual(result["count"], 3)
        project_id = result["projects"][0]["project_id"]
        detail = get_project_detail(project_id)
        self.assertEqual(detail["project"]["name"], "Python 学习答疑助手")
        self.assertFalse(get_project_detail(999)["ok"])

    def test_natural_language_project_question_uses_database_tools(self) -> None:
        class ProjectTools:
            async def list_tools(self):
                return [
                    {
                        "name": "search_projects",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "direction": {"type": "string"},
                                "status": {"type": "string"},
                                "limit": {"type": "integer"},
                            },
                        },
                    },
                    {
                        "name": "get_project_detail",
                        "inputSchema": {
                            "type": "object",
                            "properties": {"project_id": {"type": "integer"}},
                            "required": ["project_id"],
                        },
                    },
                ]

            async def call_tool(self, name, arguments):
                if name == "search_projects":
                    return search_projects(**arguments)
                return get_project_detail(**arguments)

        question = (
            "看一下方向为‘学习伴侣’且状态为‘进行中’的编号最小项目的具体信息，"
            "包括项目名称、负责人和下一里程碑。"
        )
        llm = ScriptedLLM(
            [
                '{"type":"final","answer":"正在查询。"}',
                '{"type":"final","answer":"已经找到。"}',
                '{"type":"final","answer":"查询完成。"}',
            ]
        )
        result = asyncio.run(run_react(question, llm, ProjectTools()))
        called = [
            item["action"]["tool"]
            for item in result.trace
            if item.get("action", {}).get("type") == "tool"
        ]
        self.assertEqual(called, ["search_projects", "get_project_detail"])
        self.assertEqual(result.status, "completed")
        self.assertIn("Python 学习答疑助手", result.answer)
        self.assertIn("教师示例A", result.answer)
        self.assertIn("完成工具调用联调", result.answer)


if __name__ == "__main__":
    unittest.main(verbosity=2)
