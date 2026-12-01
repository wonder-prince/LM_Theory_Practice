# ============================================================
# 文件作用：学生练习版的最小 ReAct 动作处理。
# 练习目标：从模型文本中读出一个 JSON 动作，再执行相应工具。
# ============================================================

"""学生练习：补全最小ReAct循环中的两处TODO。"""

from __future__ import annotations

import json


def parse_action(model_text: str) -> dict:
    """把模型返回的JSON文本转换为Python字典。"""
    # 代码块一：解析模型动作，并拒绝协议之外的 type。
    # TODO 1：使用json.loads解析，并检查type是否为tool或final。
    raise NotImplementedError


async def execute_action(action: dict, tools) -> dict:
    """执行工具动作，或返回最终答案。"""
    # 代码块二：tool 交给工具执行，final 直接取出最终回答。
    # TODO 2：tool动作调用tools.call_tool；final动作直接返回answer。
    raise NotImplementedError
