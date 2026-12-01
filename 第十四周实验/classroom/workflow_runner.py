# 教学说明：本文件用于在 LangChain 与 LangGraph 两种编排实现之间进行统一分发。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""在 LangChain 与 LangGraph 两种编排实现之间进行统一分发。"""

from __future__ import annotations

from typing import Literal

from langchain_agent import run_agent as run_langchain_agent
from langgraph_agent import run_agent as run_langgraph_agent
from llm_client import DecisionModel
from project_tools import ProjectTools

FrameworkName = Literal["langchain", "langgraph"]


def run_workflow(framework: FrameworkName, model: DecisionModel, tools: ProjectTools, task: str, max_steps: int = 8):
    if framework == "langchain":
        return run_langchain_agent(model, tools, task, max_steps)
    if framework == "langgraph":
        return run_langgraph_agent(model, tools, task, max_steps)
    raise ValueError(f"未知框架：{framework}")
