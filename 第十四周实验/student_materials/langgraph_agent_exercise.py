# 教学说明：本文件用于学生练习：补全固定工作流中的补丁检查与验收判断。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""学生练习：补全固定工作流中的补丁检查与验收判断。"""

from __future__ import annotations


def validate_patch(source: str, old_text: str, new_text: str) -> bool:
    """只有旧文本唯一存在且新旧内容不同时才允许写入。"""
    # TODO 1：完成补丁的最小安全检查。
    raise NotImplementedError


def verification_status(initial_tests_ok: bool, final_tests_ok: bool) -> str:
    """返回 completed 或 failed_verification。"""
    # TODO 2：必须先观察失败，再观察成功，才能认定修复完成。
    raise NotImplementedError
