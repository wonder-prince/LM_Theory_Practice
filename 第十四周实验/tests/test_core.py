# 教学说明：本文件用于验证核心流程、边界条件和预期结果。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


CLASSROOM = Path(__file__).resolve().parents[1] / "classroom"
sys.path.insert(0, str(CLASSROOM))

from agent_api import create_app  # noqa: E402
from langchain_agent import run_agent as run_langchain_agent  # noqa: E402
from langgraph_agent import run_agent  # noqa: E402
from llm_client import ScriptedModel, parse_action  # noqa: E402
from project_tools import ProjectTools  # noqa: E402
from project_scenario import DEFAULT_TASK, summarize_history  # noqa: E402
from step04_api_client import API_CASES  # noqa: E402


BUGGY = """def discounted_total(unit_price, quantity, discount):
    return unit_price * quantity * (1 + discount)
"""

TEST_CODE = """import unittest
from price_calculator import discounted_total
class T(unittest.TestCase):
    def test_discount(self):
        self.assertEqual(discounted_total(100, 2, 0.1), 180.0)
if __name__ == '__main__': unittest.main()
"""


class Week14Tests(unittest.TestCase):
    def make_project(self, root: Path) -> None:
        (root / "price_calculator.py").write_text(BUGGY, encoding="utf-8")
        (root / "test_price_calculator.py").write_text(TEST_CODE, encoding="utf-8")

    def test_parse_json_action(self):
        action = parse_action(
            '```json\n{"type":"tool","tool":"run_project_tests","arguments":{}}\n```'
        )
        self.assertEqual(action["tool"], "run_project_tests")

    def test_model_patch_fallback_is_grounded(self):
        """0.5B 输出格式不完整时，只能依据真实失败断言和唯一源码片段兜底。"""
        from llm_client import OpenAICompatibleModel

        class FakeResponse:
            text = "not-json"

            def raise_for_status(self):
                return None

            def json(self):
                return {"choices": [{"message": {"content": "not-json"}}]}

        model = OpenAICompatibleModel("http://127.0.0.1:1/v1", "unused")
        source = BUGGY
        failure = "AssertionError: 220.0 != 180.0"
        with patch("llm_client.requests.post", return_value=FakeResponse()):
            result = model.propose_patch("修复折扣", source, failure)
        self.assertEqual(
            result["old_text"], "unit_price * quantity * (1 + discount)"
        )
        self.assertEqual(
            result["new_text"], "unit_price * quantity * (1 - discount)"
        )

    def test_path_escape_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            tools = ProjectTools(Path(tmp))
            with self.assertRaises(ValueError):
                tools.read_project_file("../secret.txt")

    def test_scripted_langgraph_repairs_and_retests(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            result = run_agent(ScriptedModel(), ProjectTools(root), "修复测试", 8)
            self.assertEqual(result["status"], "completed")
            observations = [
                item for item in result["history"] if item["kind"] == "observation"
            ]
            self.assertFalse(observations[0]["result"]["success"])
            self.assertTrue(
                observations[-1]["result"]["success"],
                observations[-1]["result"].get("output"),
            )

    def test_agent_api_schema(self):
        app = create_app("scripted")
        paths = {route.path for route in app.routes}
        self.assertIn("/health", paths)
        self.assertIn("/agent/invoke", paths)

    def test_agent_api_resets_project_by_default(self):
        from agent_api import AgentRequest

        request = AgentRequest(message="修复当前项目")
        self.assertTrue(request.reset_project)

    def test_api_demo_has_three_natural_language_cases(self):
        self.assertEqual(len(API_CASES), 3)
        self.assertTrue(all("run_project_tests" not in item for item in API_CASES))

    def test_default_task_explains_project_and_expected_result(self):
        self.assertIn("折扣总价计算器", DEFAULT_TASK)
        self.assertIn("220", DEFAULT_TASK)
        self.assertIn("180", DEFAULT_TASK)

    def test_scripted_langchain_repairs_and_retests(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            result = run_langchain_agent(ScriptedModel(), ProjectTools(root), "修复测试", 8)
            self.assertEqual(result["status"], "completed")
            observations = [item for item in result["history"] if item["kind"] == "observation"]
            self.assertFalse(observations[0]["result"]["success"])
            self.assertTrue(observations[-1]["result"]["success"])

    def test_two_frameworks_have_same_tool_order(self):
        results = []
        for runner in (run_langchain_agent, run_agent):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                self.make_project(root)
                result = runner(ScriptedModel(), ProjectTools(root), "修复测试", 8)
                results.append([item["tool"] for item in result["history"] if item["kind"] == "observation"])
        self.assertEqual(results[0], results[1])

    def test_process_summary_contains_real_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_project(root)
            result = run_agent(ScriptedModel(), ProjectTools(root), DEFAULT_TASK, 8)
            summary = "\n".join(summarize_history(result["history"]))
        self.assertIn("220", summary)
        self.assertIn("!= 180.0", summary)
        self.assertIn("1 + discount", summary)
        self.assertIn("1 - discount", summary)
        self.assertIn("1项测试全部通过", summary)


if __name__ == "__main__":
    unittest.main()
