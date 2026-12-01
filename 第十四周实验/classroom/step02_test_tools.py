# 教学说明：本文件用于在调用模型前分别验证三个自定义工具。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""在调用模型前分别验证三个自定义工具。"""

from __future__ import annotations

from course_paths import OUTPUT_DIR, PROJECT_DIR, write_json
from project_tools import ProjectTools
from reset_sample_project import reset_project


def main() -> None:
    reset_project()
    tools = ProjectTools(PROJECT_DIR)
    initial = tools.run_project_tests()
    source = tools.read_project_file("price_calculator.py")
    blocked = False
    try:
        tools.read_project_file("../requirements.txt")
    except ValueError:
        blocked = True
    result = {
        "initial_tests": initial,
        "read_file": {
            "success": source["success"],
            "contains_bug": "1 + discount" in source["content"],
        },
        "path_escape_rejected": blocked,
    }
    output_path = OUTPUT_DIR / "step02_tools.json"
    write_json(output_path, result)
    if initial["success"]:
        raise RuntimeError("故障样例不应在修改前通过测试")
    if not result["read_file"]["contains_bug"] or not blocked:
        raise RuntimeError("读取工具或路径隔离检查失败")
    print("起始测试：折扣用例未通过（符合本次练习的预期）")
    print("代码检查：已找到待修改的折扣公式")
    print("路径保护：已拒绝读取样例项目之外的文件")
    print(f"结果已保存：{output_path.relative_to(output_path.parent.parent)}")
    print("PASS Step 02")


if __name__ == "__main__":
    main()
