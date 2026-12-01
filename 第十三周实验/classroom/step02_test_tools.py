# ============================================================
# 文件作用：在接入 ReAct 前，单独验证计算器和网络搜索是否可用。
# 验证内容：正常计算、危险表达式拦截、实时搜索和结果文件保存。
# ============================================================

from __future__ import annotations

import argparse

from course_paths import save_json
from tool_functions import safe_calculator, web_search


# ============================================================
# 代码块一：依次运行两种工具并保存完整结果
# 终端只打印便于检查的摘要，详细数据写入 outputs/step02_tools.json。
# ============================================================
def main(expression: str, query: str) -> None:
    # 步骤一：用学生给出的表达式完成一次正常计算。
    calculation = safe_calculator(expression)

    # 步骤二：提交一条危险表达式，确认计算器只会拒绝而不会执行它。
    rejected = safe_calculator("__import__('os').system('whoami')")

    # 步骤三：用学生给出的关键词完成一次真实网络搜索。
    search = web_search(query, limit=3)

    # 步骤四：把三个完整结果保存到JSON，便于课后查看细节。
    report = {
        "calculator_valid": calculation,
        "calculator_unsafe": rejected,
        "web_search": search,
    }
    path = save_json("step02_tools.json", report)

    # 步骤五：先判断三项检查是否通过，再输出简短中文摘要。
    if calculation.get("ok") is not True:
        raise SystemExit(f"计算器验证失败：{calculation.get('error', '')}")
    if rejected.get("ok") is not False:
        raise SystemExit("安全检查失败：危险表达式没有被拒绝")
    if search.get("ok") is not True:
        raise SystemExit(f"网络搜索验证失败：{search.get('error', '')}")
    first_title = search["results"][0]["title"]
    print(f"计算结果：{calculation['result']}")
    print("安全检查：危险表达式已拒绝")
    print(f"搜索结果：{first_title}")
    print(f"结果已保存：{path.relative_to(path.parent.parent)}")
    assert rejected.get("ok") is False
    assert search.get("result_count", 0) >= 1
    print("PASS Step 02")


if __name__ == "__main__":
    # 代码块二：允许学生在命令行中替换算式和搜索关键词。
    parser = argparse.ArgumentParser(description="独立验证计算器和实时网络搜索工具")
    parser.add_argument(
        "--expression",
        default="(125 * 36) + sqrt(81)",
        help="交给安全计算器的表达式",
    )
    parser.add_argument(
        "--query",
        default="Transformer 模型",
        help="发送给中文维基百科API的搜索词",
    )
    args = parser.parse_args()
    main(args.expression, args.query)
