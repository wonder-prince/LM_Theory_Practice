# 教学说明：本文件用于把课堂样例恢复到统一的练习起点。
# 这个起点特意保留一处错误折扣公式，供学生完成“发现—修改—复测”。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""把课堂样例恢复到统一的练习起点。"""

from __future__ import annotations

import shutil

from course_paths import FIXTURE_DIR, PROJECT_DIR


def reset_project() -> None:
    source = FIXTURE_DIR / "price_calculator_buggy.py"
    target = PROJECT_DIR / "price_calculator.py"
    if not source.is_file():
        raise FileNotFoundError(f"缺少故障模板：{source}")
    PROJECT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)


if __name__ == "__main__":
    reset_project()
    print(f"已恢复课堂初始版本（包含待修改的折扣公式）：{PROJECT_DIR / 'price_calculator.py'}")
