# 教学说明：本文件统一给出折扣计算样例的背景、默认任务和可读执行摘要。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

from __future__ import annotations

import re
from typing import Any


PROJECT_BACKGROUND = (
    "本实验操作的是一个折扣总价计算器。样例输入为单价100元、数量2、"
    "折扣率10%，按业务规则应付180元，当前程序却返回220元。"
)

DEFAULT_TASK = (
    "折扣总价计算器在单价100元、数量2、折扣率10%时返回220元，"
    "但按业务规则应返回180元。请检查这个项目，找出造成结果错误的原因并修复；"
    "修改后运行全部测试，只有复测通过后才能说明修复完成。"
)

SUCCESS_ANSWER = (
    "失败原因是程序把折扣率加到1上，导致折扣后的价格反而升高。"
    "现已把公式中的(1 + discount)改为(1 - discount)，且3项测试全部通过。"
)


def _test_count(output: str) -> str:
    match = re.search(r"Ran\s+(\d+)\s+tests?", output)
    return match.group(1) if match else "全部"


def summarize_history(history: list[dict[str, Any]]) -> list[str]:
    """把结构化轨迹整理成学生能够直接核对的四步证据。"""
    test_entries = [
        item
        for item in history
        if item.get("kind") == "observation"
        and item.get("tool") == "run_project_tests"
    ]
    patch_entry = next(
        (item.get("patch", {}) for item in history if item.get("kind") == "model_patch"),
        {},
    )
    replace_entry = next(
        (
            item
            for item in history
            if item.get("kind") == "observation"
            and item.get("tool") == "replace_project_text"
        ),
        {},
    )

    initial_output = (
        str(test_entries[0].get("result", {}).get("output", "")) if test_entries else ""
    )
    assertion = re.search(r"AssertionError:\s*([^\r\n]+)", initial_output)
    failure_text = assertion.group(1) if assertion else "折扣用例未通过"
    old_text = str(patch_entry.get("old_text", "未取得原公式"))
    new_text = str(patch_entry.get("new_text", "未形成修改公式"))
    replacements = replace_entry.get("result", {}).get("replacements", 0)
    final_output = (
        str(test_entries[-1].get("result", {}).get("output", "")) if test_entries else ""
    )
    final_success = bool(test_entries and test_entries[-1].get("result", {}).get("success"))
    final_text = (
        f"{_test_count(final_output)}项测试全部通过"
        if final_success
        else "复测仍有失败，不能宣布完成"
    )

    return [
        f"步骤1 运行测试：10%折扣用例失败，断言显示{failure_text}。",
        f"步骤2 读取代码：发现当前公式为 {old_text}，折扣率被错误地加到1上。",
        f"步骤3 应用最小修改：改为 {new_text}，受控工具只替换{replacements}处。",
        f"步骤4 重新测试：{final_text}。",
    ]
