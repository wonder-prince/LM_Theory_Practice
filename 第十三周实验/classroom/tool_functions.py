# ============================================================
# 文件作用：实现第十三周使用的计算器和网络搜索工具。
# 阅读顺序：先看工具说明，再看安全计算，最后看网络请求与结果整理。
# ============================================================

from __future__ import annotations

import ast
import html
import math
import operator
import os
import re
import time
from typing import Any, Callable
from urllib.parse import quote

import requests


WIKIPEDIA_API = "https://zh.wikipedia.org/w/api.php"

# ============================================================
# 代码块一：准备工具说明和可选的离线演示数据
# TOOL_SCHEMAS 只告诉模型“有哪些工具、参数怎么写”，它不会执行工具。
# 真正的计算和联网分别由 safe_calculator 与 web_search 完成。
# ============================================================
# 这些记录只用于教师明确开启的离线演示，不参与默认网络搜索。
# 默认情况下，web_search 必须访问 MediaWiki API；网络失败会直接返回错误。
_OFFLINE_SEARCH_FALLBACK = [
    {
        "keys": ("transformer", "变换器"),
        "title": "Transformer架构",
        "snippet": "Transformer是一种基于多头注意力机制的神经网络架构，现代版Transformer于2017年由谷歌大脑团队提出。",
        "url": "https://zh.wikipedia.org/wiki/Transformer%E6%9E%B6%E6%9E%84",
    },
    {
        "keys": ("attentionisallyouneed",),
        "title": "Attention Is All You Need",
        "snippet": "《Attention Is All You Need》是2017年由谷歌八位科学家联合发表的一篇机器学习研究论文。",
        "url": "https://zh.wikipedia.org/wiki/Attention_Is_All_You_Need",
    },
    {
        "keys": ("transformer", "变换器"),
        "title": "Attention Is All You Need",
        "snippet": "《Attention Is All You Need》是2017年发表的研究论文，论文提出了Transformer架构。",
        "url": "https://zh.wikipedia.org/wiki/Attention_Is_All_You_Need",
    },
    {
        "keys": ("python", "蟒蛇语言"),
        "title": "Python",
        "snippet": "Python由吉多·范罗苏姆创造，第一版于1991年首次发布。",
        "url": "https://zh.wikipedia.org/wiki/Python",
    },
    {
        "keys": ("月球", "moon"),
        "title": "月球",
        "snippet": "月球是地球唯一的天然卫星，其平均半径约为1737.5千米。",
        "url": "https://zh.wikipedia.org/wiki/%E6%9C%88%E7%90%83",
    },
]

TOOL_SCHEMAS = [
    {
        "name": "calculator",
        "description": "对明确的数学表达式进行精确计算。需要计算时使用，不用于查询事实。",
        "inputSchema": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "数学表达式，例如 (125*36)+sqrt(81)",
                }
            },
            "required": ["expression"],
            "additionalProperties": False,
        },
    },
    {
        "name": "web_search",
        "description": "通过中文维基百科公开API进行网络搜索，返回标题、摘要和来源链接。需要外部事实时使用。",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "简洁的中文或英文搜索词"},
                "limit": {
                    "type": "integer",
                    "description": "返回结果数，范围1至5",
                    "minimum": 1,
                    "maximum": 5,
                    "default": 3,
                },
            },
            "required": ["query"],
            "additionalProperties": False,
        },
    },
]


_BINARY_OPERATORS: dict[type[ast.operator], Callable[[float, float], float]] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
_UNARY_OPERATORS: dict[type[ast.unaryop], Callable[[float], float]] = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}
_FUNCTIONS: dict[str, Callable[..., float]] = {
    "abs": abs,
    "round": round,
    "sqrt": math.sqrt,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "log": math.log,
    "log10": math.log10,
}
_CONSTANTS = {"pi": math.pi, "e": math.e}


# ============================================================
# 代码块二：安全计算器
# 程序先把表达式解析成语法树，只允许白名单中的数字、运算符和函数。
# 这样既能完成正常计算，也能拒绝导入模块、执行系统命令等危险写法。
# ============================================================
def _evaluate_node(node: ast.AST) -> float:
    if isinstance(node, ast.Expression):
        return _evaluate_node(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
        return node.value
    if isinstance(node, ast.Name) and node.id in _CONSTANTS:
        return _CONSTANTS[node.id]
    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPERATORS:
        left = _evaluate_node(node.left)
        right = _evaluate_node(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 12:
            raise ValueError("幂指数绝对值不能超过12")
        return _BINARY_OPERATORS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPERATORS:
        return _UNARY_OPERATORS[type(node.op)](_evaluate_node(node.operand))
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in _FUNCTIONS:
        if node.keywords:
            raise ValueError("函数不接受关键字参数")
        args = [_evaluate_node(arg) for arg in node.args]
        return _FUNCTIONS[node.func.id](*args)
    raise ValueError(f"不允许的表达式节点：{type(node).__name__}")


def _format_number(value: float) -> str:
    if isinstance(value, int) or (isinstance(value, float) and value.is_integer()):
        return str(int(value))
    return format(value, ".12g")


def safe_calculator(expression: str) -> dict[str, Any]:
    # 步骤一：清理输入，并拒绝空表达式或过长表达式。
    expression = expression.strip()
    if not expression:
        return {"ok": False, "error": "表达式不能为空"}
    if len(expression) > 200:
        return {"ok": False, "error": "表达式长度不能超过200个字符"}
    try:
        # 步骤二：把文本解析成语法树，并限制语法树的复杂度。
        tree = ast.parse(expression, mode="eval")
        if sum(1 for _ in ast.walk(tree)) > 50:
            raise ValueError("表达式过于复杂")

        # 步骤三：只计算白名单语法节点，再检查结果是否为有限数值。
        result = _evaluate_node(tree)
        if not math.isfinite(float(result)) or abs(float(result)) > 1e100:
            raise ValueError("计算结果超出允许范围")
        return {"ok": True, "expression": expression, "result": _format_number(result)}
    except (SyntaxError, TypeError, ValueError, ZeroDivisionError, OverflowError) as exc:
        # 步骤四：把非法语法、危险调用或计算异常转换成可读错误。
        return {"ok": False, "expression": expression, "error": str(exc)}


# ============================================================
# 代码块三：教师可选的离线回退
# 只有显式设置 WEEK13_ALLOW_OFFLINE_SEARCH_FALLBACK=1 时才会使用。
# 正常课堂运行仍然访问真实的 MediaWiki API。
# ============================================================
def _offline_fallback_search(query: str, limit: int, error: str) -> dict[str, Any] | None:
    normalized = re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", query.lower())
    items = []
    for snapshot in _OFFLINE_SEARCH_FALLBACK:
        if any(key in normalized for key in snapshot["keys"]):
            items.append({key: value for key, value in snapshot.items() if key != "keys"})
    if not items:
        return None
    selected = items[:limit]
    return {
        "ok": True,
        "provider": "教师离线演示数据",
        "query": query,
        "result_count": len(selected),
        "results": selected,
        "cached": True,
        "warning": f"实时检索暂不可用，已按教师设置改用离线演示数据：{error}",
    }


# ============================================================
# 代码块四：实时网络搜索
# 函数内部按照“检查输入、访问接口、整理结果、处理失败”分段执行。
# ============================================================
def web_search(query: str, limit: int = 3, timeout: float = 10.0) -> dict[str, Any]:
    # 步骤一：整理并校验输入。
    # 空关键词、过长关键词会直接返回错误；结果数量被限制在1至5条。
    query = query.strip()
    if not query:
        return {"ok": False, "error": "搜索词不能为空", "results": []}
    if len(query) > 120:
        return {"ok": False, "error": "搜索词长度不能超过120个字符", "results": []}
    limit = max(1, min(int(limit), 5))

    # 步骤二：准备请求参数并访问真实的MediaWiki接口。
    # gsrsearch中放入的是本次运行收到的关键词，不是预先写死的网址。
    # generator=search 可在一次请求中同时完成检索和页面导语读取，
    # 比“先搜索、再查导语”更不容易触发课堂共享网络的请求频率限制。
    params = {
        "action": "query",
        "generator": "search",
        "gsrsearch": query,
        "gsrlimit": limit,
        "prop": "extracts",
        "exintro": 1,
        "explaintext": 1,
        "format": "json",
        "utf8": 1,
    }
    headers = {"User-Agent": "LLMCourseWeek13/1.0 (classroom experiment)"}
    try:
        response = requests.get(WIKIPEDIA_API, params=params, headers=headers, timeout=timeout)
        if response.status_code == 429:
            # 请求过快时按服务器提示短暂等待，并自动重试一次。
            time.sleep(min(float(response.headers.get("Retry-After", "1") or 1), 2.0))
            response = requests.get(WIKIPEDIA_API, params=params, headers=headers, timeout=timeout)
        response.raise_for_status()

        # 步骤三：解析接口返回的JSON。
        # 按搜索顺序提取标题和摘要，再根据标题生成可直接打开的来源链接。
        payload = response.json()
        pages = list(payload.get("query", {}).get("pages", {}).values())
        pages.sort(key=lambda page: int(page.get("index", 999999)))
        items = []
        for item in pages:
            title = str(item.get("title", "")).strip()
            snippet = " ".join(
                html.unescape(re.sub(r"<[^>]+>", "", str(item.get("extract", "")))).split()
            )
            items.append(
                {
                    "title": title,
                    "snippet": snippet[:500],
                    "url": f"https://zh.wikipedia.org/wiki/{quote(title.replace(' ', '_'))}",
                }
            )
        return {
            "ok": bool(items),
            "provider": "Wikipedia MediaWiki API",
            "query": query,
            "result_count": len(items),
            "results": items,
            **({} if items else {"error": "没有找到结果"}),
        }
    except (requests.RequestException, ValueError) as exc:
        # 步骤四：处理网络错误或无效返回。
        # 默认直接说明搜索失败；只有教师主动开启时才使用离线演示数据。
        # 这样可以避免把固定记录误认为刚刚从网络搜索到的结果。
        if os.getenv("WEEK13_ALLOW_OFFLINE_SEARCH_FALLBACK", "0") == "1":
            fallback = _offline_fallback_search(query, limit, str(exc))
            if fallback:
                return fallback
        return {
            "ok": False,
            "provider": "Wikipedia MediaWiki API",
            "query": query,
            "error": (
                f"网络搜索失败：{exc}。当前未使用离线数据；"
                "如教师需要离线演示，可设置WEEK13_ALLOW_OFFLINE_SEARCH_FALLBACK=1。"
            ),
            "results": [],
        }


# ============================================================
# 代码块五：本地工具分发入口
# ReAct 只提交工具名和参数，本函数负责把请求交给相应的真实函数。
# ============================================================
def call_direct_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == "calculator":
        return safe_calculator(str(arguments.get("expression", "")))
    if name == "web_search":
        return web_search(str(arguments.get("query", "")), int(arguments.get("limit", 3)))
    return {"ok": False, "error": f"未知工具：{name}"}
