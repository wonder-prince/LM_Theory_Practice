# 教学说明：本文件用于使用 LangChain Runnable 编排受控的线性修复工作流。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""使用 LangChain Runnable 编排受控的线性修复工作流。"""

from __future__ import annotations

from typing import Any, TypedDict, cast

from langchain_core.runnables import RunnableLambda

from llm_client import DecisionModel
from project_scenario import SUCCESS_ANSWER
from project_tools import ProjectTools


class AgentState(TypedDict):
    task: str
    history: list[dict[str, Any]]
    source: str
    initial_test_output: str
    patch: dict[str, Any]
    answer: str
    status: str
    step: int


def _updated(state: AgentState, **changes: Any) -> AgentState:
    return cast(AgentState, {**state, **changes})


def build_agent(model: DecisionModel, tools: ProjectTools):
    """把四个普通 Python 函数串成 RunnableSequence。"""

    def inspect_project(state: AgentState) -> AgentState:
        tests = tools.run_project_tests()
        source = tools.read_project_file("price_calculator.py")
        history = [
            *state["history"],
            {"kind": "observation", "tool": "run_project_tests", "arguments": {}, "result": tests},
            {"kind": "observation", "tool": "read_project_file", "arguments": {"path": "price_calculator.py"}, "result": source},
        ]
        return _updated(state, history=history, source=source["content"], initial_test_output=tests["output"], step=state["step"] + 1)

    def propose_patch(state: AgentState) -> AgentState:
        patch = model.propose_patch(state["task"], state["source"], state["initial_test_output"])
        return _updated(state, patch=patch, history=[*state["history"], {"kind": "model_patch", "patch": patch}], step=state["step"] + 1)

    def apply_patch(state: AgentState) -> AgentState:
        patch = state["patch"]
        try:
            result = tools.replace_project_text("price_calculator.py", patch["old_text"], patch["new_text"])
        except Exception as exc:
            result = {"success": False, "error": f"{type(exc).__name__}: {exc}"}
        return _updated(state, history=[*state["history"], {"kind": "observation", "tool": "replace_project_text", "arguments": {"path": "price_calculator.py", "old_text": patch["old_text"], "new_text": patch["new_text"]}, "result": result}], step=state["step"] + 1)

    def verify_project(state: AgentState) -> AgentState:
        result = tools.run_project_tests()
        success = bool(result["success"])
        answer = SUCCESS_ANSWER if success else "补丁应用后测试仍未通过，任务不能标记为完成。"
        return _updated(state, history=[*state["history"], {"kind": "observation", "tool": "run_project_tests", "arguments": {}, "result": result}], status="completed" if success else "failed_verification", answer=answer, step=state["step"] + 1)

    return RunnableLambda(inspect_project) | RunnableLambda(propose_patch) | RunnableLambda(apply_patch) | RunnableLambda(verify_project)


def run_agent(model: DecisionModel, tools: ProjectTools, task: str, max_steps: int = 8) -> AgentState:
    del max_steps
    initial: AgentState = {"task": task, "history": [], "source": "", "initial_test_output": "", "patch": {}, "answer": "", "status": "running", "step": 0}
    return cast(AgentState, build_agent(model, tools).invoke(initial))
