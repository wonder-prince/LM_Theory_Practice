# ============================================================
# 文件作用：实现完整的 ReAct 循环。
# 主线流程：读取问题 -> 模型选择动作 -> 执行工具 -> 返回 Observation
#          -> 再次判断 -> 输出最终答案或安全停止。
# ============================================================

from __future__ import annotations

import json
import re
import time
from dataclasses import dataclass
from typing import Any, Protocol

from tool_functions import TOOL_SCHEMAS, call_direct_tool


# ============================================================
# 代码块一：统一工具提供方式和运行结果格式
# 本地函数与 MCP 工具遵守同一接口，ReAct 主循环不用关心工具来源。
# ============================================================
class ToolProvider(Protocol):
    async def list_tools(self) -> list[dict[str, Any]]: ...

    async def call_tool(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]: ...


class DirectToolProvider:
    async def list_tools(self) -> list[dict[str, Any]]:
        return TOOL_SCHEMAS

    async def call_tool(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        return call_direct_tool(name, arguments)


@dataclass
class ReactResult:
    question: str
    answer: str
    status: str
    steps: int
    elapsed_ms: float
    trace: list[dict[str, Any]]

    def to_dict(self) -> dict[str, Any]:
        return {
            "question": self.question,
            "answer": self.answer,
            "status": self.status,
            "steps": self.steps,
            "elapsed_ms": round(self.elapsed_ms, 3),
            "trace": self.trace,
        }


# ============================================================
# 代码块二：解析模型交回的 JSON 动作
# 这里修正常见格式和字段别名，但不会凭空编造工具结果或外部事实。
# ============================================================
def parse_action(text: str) -> dict[str, Any]:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.strip("`")
        if cleaned.lower().startswith("json"):
            cleaned = cleaned[4:].strip()
    start, end = cleaned.find("{"), cleaned.rfind("}")
    if start < 0 or end < start:
        raise ValueError("模型输出中没有JSON对象")
    # 0.5B模型偶尔会输出中文弯引号或全角逗号。这里只修复标点和常见字段别名，
    # 不会替模型补造表达式、搜索词或工具结果。
    candidate = cleaned[start : end + 1].translate(
        str.maketrans({"“": '"', "”": '"', "，": ",", "：": ":"})
    )
    def first_value_wins(pairs):
        # 一轮只能执行一个动作。若小模型错误地重复tool/arguments字段，保留先写的动作。
        result = {}
        for key, value in pairs:
            if key not in result:
                result[key] = value
        return result

    try:
        data = json.loads(candidate, object_pairs_hook=first_value_wins)
    except json.JSONDecodeError:
        # 小模型有时把Observation原样放入answer，却忘记转义内部双引号。
        # 仅在外层明确声明final时提取这段内容，并把常见工具结果转成自然语言。
        marker = '"answer":"'
        if '"type":"final"' not in candidate or marker not in candidate:
            raise
        answer_text = candidate.split(marker, 1)[1]
        if answer_text.endswith("}"):
            answer_text = answer_text[:-1]
        if answer_text.endswith('"'):
            answer_text = answer_text[:-1]
        answer_text = answer_text.strip()
        if answer_text.startswith("{") and answer_text.endswith("}"):
            try:
                embedded = json.loads(answer_text)
            except json.JSONDecodeError:
                embedded = None
            if isinstance(embedded, dict) and embedded.get("result") is not None:
                answer_text = f"计算结果为{embedded['result']}。"
        data = {"type": "final", "answer": answer_text}
    if "arguments" not in data:
        if isinstance(data.get("argument"), dict):
            data["arguments"] = data.pop("argument")
        elif isinstance(data.get("args"), dict):
            data["arguments"] = data.pop("args")
        elif isinstance(data.get("tool_args"), dict):
            data["arguments"] = data.pop("tool_args")

    aliases = {
        "math": "calculator",
        "mathlib": "calculator",
        "calculation_tool": "calculator",
        "calculate": "calculator",
        "search": "web_search",
        "search_result": "web_search",
        "search_tool": "web_search",
        "websearch": "web_search",
        "wiki_search": "web_search",
        "wikipedia": "web_search",
    }
    if isinstance(data.get("tool"), str):
        original_tool = data["tool"]
        normalized_tool = aliases.get(original_tool.lower(), original_tool)
        if normalized_tool == original_tool and any(
            keyword in original_tool for keyword in ("计算器", "数学运算", "除法")
        ):
            normalized_tool = "calculator"
        if normalized_tool == original_tool and any(
            keyword in original_tool for keyword in ("网络搜索", "网页搜索", "维基搜索")
        ):
            normalized_tool = "web_search"
        data["tool"] = normalized_tool
    if isinstance(data.get("arguments"), dict):
        arguments = data["arguments"]
        if "expression" not in arguments and "expr" in arguments:
            arguments["expression"] = arguments.pop("expr")
        if "expression" not in arguments and "input" in arguments:
            arguments["expression"] = arguments.pop("input")
        if "query" not in arguments and "keyword" in arguments:
            arguments["query"] = arguments.pop("keyword")
        if "query" not in arguments and "search_query" in arguments:
            arguments["query"] = arguments.pop("search_query")
    # 小型本地模型有时把工具名直接放入type。这里先规范化，再按统一格式执行。
    compact_type = aliases.get(str(data.get("type", "")).lower(), data.get("type"))
    if compact_type in {"calculator", "web_search"}:
        data.pop("type", None)
        tool_name = compact_type
        reason = data.pop("reason", "")
        data = {"type": "tool", "tool": tool_name, "arguments": data, "reason": reason}
    if data.get("type") == "tool":
        if not isinstance(data.get("tool"), str) or not isinstance(data.get("arguments"), dict):
            raise ValueError("工具动作必须包含tool字符串和arguments对象")
    elif data.get("type") == "final":
        if not isinstance(data.get("answer"), str) or not data["answer"].strip():
            raise ValueError("最终动作必须包含非空answer")
    else:
        raise ValueError("type只能是tool或final")
    return data


# ============================================================
# 代码块三：把工具目录和运行规则整理成短提示
# 0.5B 模型上下文较小，因此只保留做出工具选择所需的信息。
# ============================================================
def _compact_tool_catalog(tools: list[dict[str, Any]]) -> str:
    """把完整MCP工具定义压缩成小模型容易读取的短目录。"""
    lines = []
    for tool in tools:
        schema = tool.get("inputSchema", {})
        properties = schema.get("properties", {})
        required = set(schema.get("required", []))
        arguments = []
        for name, spec in properties.items():
            suffix = "" if name in required else "?"
            arguments.append(f"{name}{suffix}:{spec.get('type', 'any')}")
        lines.append(f"- {tool.get('name')}({', '.join(arguments)})")
    return "\n".join(lines)


def _system_prompt(tools: list[dict[str, Any]]) -> str:
    catalog = _compact_tool_catalog(tools)
    return f"""你是ReAct智能体。每轮只输出一个JSON对象，不要其他文字。
调用工具：{{"type":"tool","tool":"工具名","arguments":{{参数}},"reason":"简短理由"}}
最终回答：{{"type":"final","answer":"只依据Observation作答"}}
计算用calculator；外部事实用web_search；可连续调用工具。
搜索后答案复制一个url；不得编造Observation中没有的信息。
工具：
{catalog}"""


# ============================================================
# 代码块四：从自然语言问题中判断需要的事实和计算
# 学生可以直接正常提问，不必在问题中写出工具名或参数名。
# ============================================================
def _first_position(text: str, keywords: tuple[str, ...]) -> int | None:
    positions = [text.find(keyword) for keyword in keywords if keyword in text]
    return min(positions) if positions else None


def _extract_search_query(question: str) -> str | None:
    """从自然语言题目中提取可执行的搜索词，并优先遵守“严格写成”约束。"""
    strict = re.search(
        r"query\s*严格写成\s*[“\"']([^”\"']+)[”\"']",
        question,
        flags=re.IGNORECASE,
    )
    if strict:
        return strict.group(1).strip()

    # 论文、书名等实体常写在书名号中，可直接作为搜索词，不要求学生描述工具参数。
    titled = re.search(r"《([^》]+)》", question)
    if titled:
        return titled.group(1).strip()

    fact_question = re.search(
        r"^(?:请问)?(.+?)(?:最初)?(?:是)?(?:哪一年|何时)(?:发布|发表|问世)",
        question,
    )
    if fact_question:
        query = fact_question.group(1).strip()
        query = re.sub(r"^([A-Za-z][A-Za-z0-9.+#-]*)\s*语言$", r"\1", query)
        return query or None

    if "月球" in question and any(keyword in question for keyword in ("半径", "直径")):
        return "月球 平均半径"

    query = question
    prefixes = (
        "必须使用网络搜索查找",
        "使用网络搜索查找",
        "网络搜索查找",
        "必须使用搜索查找",
        "查一下",
        "先搜索",
        "搜索",
        "查找",
    )
    for prefix in prefixes:
        if prefix in query:
            query = query.split(prefix, 1)[1]
            break
    else:
        return None
    query = re.split(
        r"[；;，,。！？?]|再(?:调用|使用|计算)|并(?:给出|提供|说明)|从结果|然后",
        query,
        maxsplit=1,
    )[0]
    query = re.sub(r"^(?:一下|有关|关于)", "", query)
    query = query.strip(" 。！？?：:")
    # 搜索引擎更适合接收实体名，而不是整句提问。这里去掉“诞生年份”等问法，
    # 并把“Python语言”简化为实体名“Python”，避免检索到其他编程语言。
    query = re.sub(
        r"的?(?:诞生|首次发布|最初发布|发布|问世|发明)(?:年份|时间|日期)?$",
        "",
        query,
    ).strip()
    query = re.sub(r"^([A-Za-z][A-Za-z0-9.+#-]*)\s*语言$", r"\1", query)
    query = re.sub(r"(?:的)?相关(?:资料|条目)$", "", query).strip()
    return query or None


def _extract_arithmetic_expression(question: str) -> str | None:
    """识别课堂问题中的常见中文算式，并转换为安全计算器可接受的表达式。"""
    normalized = question.replace("×", "*").replace("÷", "/")
    normalized = re.sub(
        r"(\d+(?:\.\d+)?)\s*除以\s*(\d+(?:\.\d+)?)",
        r"\1/\2",
        normalized,
    )
    normalized = re.sub(
        r"(\d+(?:\.\d+)?)\s*乘以\s*(\d+(?:\.\d+)?)",
        r"\1*\2",
        normalized,
    )
    normalized = re.sub(r"√\s*\(?\s*(\d+(?:\.\d+)?)\s*\)?", r"sqrt(\1)", normalized)

    compound = re.search(
        r"(\(\s*\d+(?:\.\d+)?\s*[+\-*/]\s*\d+(?:\.\d+)?\s*\)"
        r"\s*[+\-*/]\s*(?:sqrt\(\d+(?:\.\d+)?\)|\d+(?:\.\d+)?))",
        normalized,
    )
    if compound:
        return re.sub(r"\s+", "", compound.group(1))
    simple = re.search(
        r"(\d+(?:\.\d+)?\s*(?:\*\*|//|[+\-*/])\s*\d+(?:\.\d+)?)",
        normalized,
    )
    return re.sub(r"\s+", "", simple.group(1)) if simple else None


def _required_tools(question: str, allowed_names: set[str]) -> list[str]:
    """按题目中出现的先后顺序建立工具计划。"""
    lowered = question.lower()
    planned: list[tuple[int, str]] = []
    if "web_search" in allowed_names:
        position = _first_position(
            lowered,
            (
                "web_search",
                "网络搜索",
                "网页搜索",
                "先搜索",
                "搜索",
                "查找",
                "查一下",
                "哪一年",
                "何时",
                "来源",
                "来源链接",
                "相关资料",
                "半径",
            ),
        )
        if position is not None:
            planned.append((position, "web_search"))
    if "calculator" in allowed_names:
        position = _first_position(
            lowered,
            (
                "calculator",
                "计算器",
                "再计算",
                "计算",
                "算出",
                "除以",
                "乘以",
                "相差多少",
                "相隔多少",
                "直径",
            ),
        )
        if position is not None or _extract_arithmetic_expression(question):
            planned.append((position if position is not None else len(question), "calculator"))
    # 数据库问题应允许学生使用自然语言提问。只要问题同时出现项目筛选条件，
    # 智能体就先查询候选项目；若还要求详情、负责人或里程碑，则继续读取详情。
    if "search_projects" in allowed_names and "项目" in question and any(
        keyword in question for keyword in ("方向", "状态", "编号最小", "筛选")
    ):
        planned.append((0, "search_projects"))
    if "get_project_detail" in allowed_names and "项目" in question and any(
        keyword in question
        for keyword in ("具体信息", "详情", "负责人", "里程碑", "编号最小")
    ):
        planned.append((len(question), "get_project_detail"))
    planned.sort(key=lambda item: item[0])
    return [name for _, name in planned]


def _repair_required_action(
    tool_name: str,
    question: str,
    trace: list[dict[str, Any]],
) -> dict[str, Any] | None:
    """小模型协议格式不稳时，只从题目和真实Observation恢复明确参数。"""
    if tool_name == "calculator":
        expression = _grounded_calculation_hint(question, trace)
        if not expression:
            expression = _extract_arithmetic_expression(question)
        if expression:
            return {
                "type": "tool",
                "tool": "calculator",
                "arguments": {"expression": expression},
                "reason": "根据题目中的明确算式执行计算",
            }
    if tool_name == "web_search":
        query = _extract_search_query(question)
        if query:
            return {
                "type": "tool",
                "tool": "web_search",
                "arguments": {"query": query, "limit": 3},
                "reason": "按照题目中的明确关键词进行搜索",
            }
    if tool_name == "search_projects":
        direction_match = re.search(
            r"方向(?:为|是)?\s*[‘“\"']([^’”\"']+)[’”\"']", question
        )
        status_match = re.search(
            r"状态(?:为|是)?\s*[‘“\"']([^’”\"']+)[’”\"']", question
        )
        if direction_match or status_match:
            return {
                "type": "tool",
                "tool": "search_projects",
                "arguments": {
                    "direction": direction_match.group(1).strip() if direction_match else "",
                    "status": status_match.group(1).strip() if status_match else "",
                    "limit": 5,
                },
                "reason": "按问题中的项目方向和状态筛选候选项目",
            }
    if tool_name == "get_project_detail":
        project_search = next(
            (
                item.get("observation", {})
                for item in reversed(trace)
                if item.get("observation", {}).get("ok") is True
                and item.get("observation", {}).get("projects")
            ),
            None,
        )
        if project_search:
            project_id = min(
                int(item["project_id"]) for item in project_search["projects"]
            )
            return {
                "type": "tool",
                "tool": "get_project_detail",
                "arguments": {"project_id": project_id},
                "reason": "读取筛选结果中编号最小项目的具体信息",
            }
    return None


# ============================================================
# 代码块五：控制每轮交给模型的上下文和 Observation 长度
# 只保留当前决策需要的信息，避免超过模型服务的上下文限制。
# ============================================================
def _messages_for_small_context(
    messages: list[dict[str, str]], question: str, step: int
) -> list[dict[str, str]]:
    """第十周服务只有1024 token；第二轮起只保留原问题和最近一次交互。"""
    if step == 1:
        return messages
    return [
        messages[0],
        {"role": "user", "content": "原始问题：" + question},
        *messages[-2:],
    ]


def _observation_for_model(observation: dict[str, Any]) -> dict[str, Any]:
    """轨迹保存完整结果，但只把必要字段和短摘要送回1024-token模型。"""
    compact = dict(observation)
    if isinstance(compact.get("results"), list):
        compact["results"] = [
            {
                "title": item.get("title", ""),
                "snippet": str(item.get("snippet", ""))[:240],
                "url": item.get("url", ""),
            }
            for item in compact["results"][:1]
        ]
    if isinstance(compact.get("projects"), list):
        compact["projects"] = compact["projects"][:5]
    return compact


# ============================================================
# 代码块六：从真实工具结果中选择证据并整理最终答案
# 小模型无法形成合格 final 时，也只使用已经取得的真实 Observation。
# ============================================================
def _normalize_title(value: str) -> str:
    return re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", value.lower())


def _select_search_result(search: dict[str, Any], question: str) -> dict[str, Any]:
    results = list(search.get("results", []))
    if not results:
        return {}
    query = _extract_search_query(question) or str(search.get("query", ""))
    normalized_query = _normalize_title(query)
    keywords = [
        token.lower()
        for token in re.findall(r"[A-Za-z][A-Za-z0-9]+|[\u4e00-\u9fff]{2,}", query)
        if len(token) >= 2
    ]

    def score(item: dict[str, Any]) -> tuple[int, int]:
        title = str(item.get("title", ""))
        normalized_title = _normalize_title(title)
        points = 0
        if normalized_query and normalized_title == normalized_query:
            points += 100
        elif normalized_query and (
            normalized_title in normalized_query or normalized_query in normalized_title
        ):
            points += 50
        title_lower = title.lower()
        snippet_lower = str(item.get("snippet", "")).lower()
        points += 10 * sum(keyword in title_lower for keyword in keywords)
        points += sum(keyword in snippet_lower for keyword in keywords)
        if any(keyword in question for keyword in ("半径", "半徑")):
            points += 80 if re.search(r"半[径徑]", snippet_lower) else 0
        if any(keyword in question for keyword in ("年份", "诞生", "发布", "问世")):
            points += 30 if re.search(r"(?:19|20)\d{2}年", snippet_lower) else 0
        return points, -results.index(item)

    return max(results, key=score)


def _fact_year(snippet: str) -> str | None:
    preferred_patterns = (
        r"((?:19|20)\d{2})年[^。；]{0,24}(?:发表|发布|推出|问世)",
        r"(?:发表于|发表于|发布于|推出于|问世于)\s*((?:19|20)\d{2})年",
        r"于\s*((?:19|20)\d{2})年[^。；]{0,18}(?:首次)?(?:发表|发布|推出|问世)",
    )
    for pattern in preferred_patterns:
        match = re.search(pattern, snippet)
        if match:
            return match.group(1)
    fallback = re.search(r"((?:19|20)\d{2})年", snippet)
    return fallback.group(1) if fallback else None


def _radius_fact(
    search: dict[str, Any], question: str
) -> tuple[str, str, dict[str, Any]] | None:
    selected = _select_search_result(search, question)
    candidates = [selected, *search.get("results", [])]
    seen_urls: set[str] = set()
    for result in candidates:
        url = str(result.get("url", ""))
        if not result or url in seen_urls:
            continue
        seen_urls.add(url)
        snippet = str(result.get("snippet", ""))
        match = re.search(
            r"(?:平均)?半[径徑](?:约为|約為|为|為|是|约|約|：|:)?\s*"
            r"([0-9][0-9,]*(?:\.\d+)?)\s*(千米|公里|km|KM)",
            snippet,
        )
        if match:
            return match.group(1).replace(",", ""), match.group(2), result
    return None


def _answer_from_observations(
    trace: list[dict[str, Any]], question: str = ""
) -> str:
    """当0.5B模型已完成工具调用但无法写出合法final时，用真实Observation收尾。"""
    observations = [
        item.get("observation", {})
        for item in trace
        if item.get("observation", {}).get("ok") is True
    ]
    calculator = next(
        (item for item in reversed(observations) if item.get("result") is not None),
        None,
    )
    search = next(
        (item for item in reversed(observations) if item.get("results")),
        None,
    )
    detail = next(
        (item.get("project") for item in reversed(observations) if item.get("project")),
        None,
    )
    if detail:
        return (
            f"项目名称：{detail.get('name', '')}；负责人：{detail.get('owner', '')}；"
            f"下一里程碑：{detail.get('next_milestone', '')}。"
        )
    if search:
        first = _select_search_result(search, question)
        snippet = str(first.get("snippet", ""))
        url = str(first.get("url", ""))
        if calculator:
            radius = _radius_fact(search, question) if "直径" in question else None
            if radius:
                radius_value, unit, radius_result = radius
                return (
                    f"检索结果给出的月球平均半径为{radius_value}{unit}，按“直径=2×半径”计算，"
                    f"直径约为{calculator.get('result')}{unit}。\n"
                    f"来源：{radius_result.get('url', url)}"
                )
            year = _fact_year(snippet)
            year_text = f"发表于{year}年，" if year else ""
            return (
                f"{first.get('title', '检索结果')}{year_text}与题目给定年份相差"
                f"{calculator.get('result')}年。\n来源：{url}"
            )
        release_match = (
            re.search(r"于((?:19|20)\d{2})年首次发布", snippet)
            or re.search(r"首次发布(?:于)?((?:19|20)\d{2})年", snippet)
        )
        year = _fact_year(snippet)
        if release_match and "首次发布" in question:
            return f"{first.get('title', '')}首次发布于{release_match.group(1)}年。\n来源：{url}"
        if year and any(keyword in question for keyword in ("年份", "时间", "何时", "哪一年", "诞生", "发布")):
            return f"{first.get('title', '')}的相关年份为{year}年。\n来源：{url}"
        return f"搜索结果：{first.get('title', '')}。\n来源：{url}"
    if calculator:
        return f"计算结果为{calculator.get('result')}。"
    return "工具已经执行，但模型未能形成可用的最终回答。"


def _has_successful_observation(trace: list[dict[str, Any]]) -> bool:
    return any(item.get("observation", {}).get("ok") is True for item in trace)


def _latest_search_observation(trace: list[dict[str, Any]]) -> dict[str, Any] | None:
    return next(
        (
            item.get("observation", {})
            for item in reversed(trace)
            if item.get("observation", {}).get("ok") is True
            and item.get("observation", {}).get("results")
        ),
        None,
    )


def _grounded_calculation_hint(question: str, trace: list[dict[str, Any]]) -> str | None:
    """只根据题目和真实搜索Observation生成后续计算式。"""
    search = _latest_search_observation(trace)
    if not search:
        return None
    if "直径" in question and "半径" in question:
        radius = _radius_fact(search, question)
        if radius:
            return f"{radius[0]}*2"
    if not any(keyword in question for keyword in ("相差", "相隔", "差多少年")):
        return None
    question_years = [int(value) for value in re.findall(r"(?:19|20)\d{2}", question)]
    if not question_years:
        return None
    result = _select_search_result(search, question)
    source_year = _fact_year(str(result.get("snippet", "")))
    if not source_year:
        return None
    target = question_years[0]
    return f"{target}-{source_year}"


async def run_react(
    question: str,
    llm: Any,
    tools: ToolProvider,
    max_steps: int = 6,
) -> ReactResult:
    # ========================================================
    # 代码块七：ReAct 主循环
    # 每轮最多执行一个动作；结果写入轨迹并成为下一轮 Observation。
    # 达到最大轮数、重复动作或服务异常时，程序按规则安全停止。
    # ========================================================
    started = time.perf_counter()
    tool_specs = await tools.list_tools()
    allowed_names = {item["name"] for item in tool_specs}
    messages: list[dict[str, str]] = [
        {"role": "system", "content": _system_prompt(tool_specs)},
        {"role": "user", "content": "示例：必须使用计算器计算2+3。"},
        {
            "role": "assistant",
            "content": '{"type":"tool","tool":"calculator","arguments":{"expression":"2+3"},"reason":"精确计算"}',
        },
        {"role": "user", "content": question},
    ]
    trace: list[dict[str, Any]] = []
    required_tools = _required_tools(question, allowed_names)
    called_tools: list[str] = []
    previous_signature = ""
    repeated = 0
    for step in range(1, max_steps + 1):
        model_started = time.perf_counter()
        model_error: Exception | None = None
        try:
            raw = await llm.complete(_messages_for_small_context(messages, question, step))
        except Exception as exc:  # 模型服务错误也要形成简短、可读的课堂结果。
            raw = ""
            model_error = exc
        model_ms = (time.perf_counter() - model_started) * 1000
        entry: dict[str, Any] = {"step": step, "model_output": raw, "model_ms": round(model_ms, 3)}
        if model_error is not None:
            missing = [name for name in required_tools if name not in called_tools]
            repaired = (
                _repair_required_action(missing[0], question, trace) if missing else None
            )
            if repaired:
                action = repaired
                entry["action"] = action
                entry["model_error"] = f"{type(model_error).__name__}: {model_error}"
                entry["protocol_repair"] = "模型服务暂时不可用，按题目中的明确工具约束继续"
            else:
                if not missing and _has_successful_observation(trace):
                    entry["model_error"] = f"{type(model_error).__name__}: {model_error}"
                    entry["fallback_answer"] = True
                    trace.append(entry)
                    elapsed = (time.perf_counter() - started) * 1000
                    return ReactResult(
                        question,
                        _answer_from_observations(trace, question),
                        "completed",
                        step,
                        elapsed,
                        trace,
                    )
                entry["model_error"] = f"{type(model_error).__name__}: {model_error}"
                trace.append(entry)
                elapsed = (time.perf_counter() - started) * 1000
                return ReactResult(
                    question,
                    "模型服务暂时不可用，且题目中没有可安全恢复的明确工具动作。",
                    "model_error",
                    step,
                    elapsed,
                    trace,
                )
        else:
            try:
                action = parse_action(raw)
            except (ValueError, json.JSONDecodeError) as exc:
                missing = [name for name in required_tools if name not in called_tools]
                repaired = (
                    _repair_required_action(missing[0], question, trace) if missing else None
                )
                if repaired:
                    action = repaired
                    entry["action"] = action
                    entry["protocol_repair"] = f"模型格式错误：{exc}"
                else:
                    if not missing and _has_successful_observation(trace):
                        entry["fallback_answer"] = True
                        trace.append(entry)
                        elapsed = (time.perf_counter() - started) * 1000
                        return ReactResult(
                            question,
                            _answer_from_observations(trace, question),
                            "completed",
                            step,
                            elapsed,
                            trace,
                        )
                    observation = {"ok": False, "error": f"FORMAT_ERROR：{exc}"}
                    entry["observation"] = observation
                    trace.append(entry)
                    messages.extend(
                        [
                            {"role": "assistant", "content": raw},
                            {
                                "role": "user",
                                "content": "Observation: "
                                + json.dumps(observation, ensure_ascii=False, separators=(",", ":"))
                                + "\n请修正格式，只输出一个JSON对象。",
                            },
                        ]
                    )
                    continue
        entry["action"] = action
        if action["type"] == "final":
            missing = [name for name in required_tools if name not in called_tools]
            if missing:
                repaired = _repair_required_action(missing[0], question, trace)
                if repaired:
                    entry["model_final_rejected"] = action
                    action = repaired
                    entry["action"] = action
                    entry["protocol_repair"] = "模型过早结束，按题目明确要求调用工具"
                else:
                    observation = {"ok": False, "error": "回答前还必须调用工具：" + ", ".join(missing)}
                    entry["observation"] = observation
                    trace.append(entry)
                    messages.extend(
                        [
                            {"role": "assistant", "content": json.dumps(action, ensure_ascii=False)},
                            {
                                "role": "user",
                                "content": "Observation: "
                                + json.dumps(observation, ensure_ascii=False, separators=(",", ":"))
                                + "\n请先调用缺少的工具，只输出JSON对象。",
                            },
                        ]
                    )
                    continue
            else:
                answer = action["answer"]
                successful = [
                    prior.get("observation", {})
                    for prior in trace
                    if prior.get("observation", {}).get("ok") is True
                ]
                required_facts = []
                for observation in successful:
                    if observation.get("result") is not None:
                        required_facts.append(str(observation["result"]))
                    selected = _select_search_result(observation, question)
                    for result in ([selected] if selected else []):
                        url = str(result.get("url", ""))
                        if url:
                            required_facts.append(url)
                        year = _fact_year(str(result.get("snippet", "")))
                        if year:
                            required_facts.append(year)
                    project = observation.get("project")
                    if project:
                        required_facts.extend(
                            str(project.get(field, ""))
                            for field in ("name", "owner", "next_milestone")
                            if project.get(field)
                        )
                calculator_only = any(
                    observation.get("result") is not None
                    for observation in successful
                ) and not any(observation.get("results") for observation in successful)
                if calculator_only or (
                    required_facts and any(fact not in answer for fact in required_facts)
                ):
                    answer = _answer_from_observations(trace, question)
                    entry["grounding_applied"] = True
                trace.append(entry)
                elapsed = (time.perf_counter() - started) * 1000
                return ReactResult(question, answer, "completed", step, elapsed, trace)

        tool_name = action["tool"]
        missing_before = [name for name in required_tools if name not in called_tools]
        if missing_before and tool_name != missing_before[0]:
            repaired = _repair_required_action(missing_before[0], question, trace)
            if repaired:
                entry["model_action_rejected"] = action
                action = repaired
                entry["action"] = action
                entry["protocol_repair"] = "模型选择了错误工具，按题目顺序纠正"
                tool_name = action["tool"]
            else:
                observation = {
                    "ok": False,
                    "error": f"题目明确要求下一步先调用{missing_before[0]}，本轮未执行{tool_name}",
                }
                entry["observation"] = observation
                trace.append(entry)
                messages.extend(
                    [
                        {
                            "role": "assistant",
                            "content": json.dumps(action, ensure_ascii=False, separators=(",", ":")),
                        },
                        {
                            "role": "user",
                            "content": "Observation: "
                            + json.dumps(observation, ensure_ascii=False, separators=(",", ":"))
                            + "\n请按题目顺序调用指定工具，只输出JSON对象。",
                        },
                    ]
                )
                continue
        if (
            tool_name in called_tools
            and not missing_before
            and _has_successful_observation(trace)
        ):
            entry["fallback_answer"] = True
            trace.append(entry)
            elapsed = (time.perf_counter() - started) * 1000
            return ReactResult(
                question,
                _answer_from_observations(trace, question),
                "completed",
                step,
                elapsed,
                trace,
            )
        expected_action = _repair_required_action(tool_name, question, trace)
        if expected_action and expected_action["arguments"] != action["arguments"]:
            entry["model_arguments_rejected"] = action["arguments"]
            action = {
                **action,
                "tool": expected_action["tool"],
                "arguments": expected_action["arguments"],
                "reason": expected_action.get("reason", action.get("reason", "")),
            }
            entry["action"] = action
            entry["argument_repair"] = "按题目约束或真实Observation纠正工具参数"
            tool_name = action["tool"]
        signature = json.dumps([tool_name, action["arguments"]], ensure_ascii=False, sort_keys=True)
        repeated = repeated + 1 if signature == previous_signature else 0
        previous_signature = signature
        if repeated >= 2:
            observation = {"ok": False, "error": "检测到同一工具和参数连续重复，循环已停止"}
            entry["observation"] = observation
            trace.append(entry)
            elapsed = (time.perf_counter() - started) * 1000
            return ReactResult(question, "智能体重复执行同一动作，已安全停止。", "repeated_action", step, elapsed, trace)
        if tool_name not in allowed_names:
            observation = {"ok": False, "error": f"未知工具：{tool_name}", "allowed": sorted(allowed_names)}
        else:
            expected_expression = (
                _grounded_calculation_hint(question, trace)
                if tool_name == "calculator"
                else None
            )
            actual_expression = str(action["arguments"].get("expression", "")).replace(" ", "")
            if expected_expression and actual_expression != expected_expression:
                observation = {
                    "ok": False,
                    "error": f"应依据搜索Observation计算{expected_expression}",
                }
            else:
                tool_started = time.perf_counter()
                observation = await tools.call_tool(tool_name, action["arguments"])
                entry["tool_ms"] = round((time.perf_counter() - tool_started) * 1000, 3)
                if observation.get("ok") is True:
                    called_tools.append(tool_name)
        entry["observation"] = observation
        trace.append(entry)
        remaining = [name for name in required_tools if name not in called_tools]
        next_hint = (
            "还必须调用：" + ", ".join(remaining) + "。只输出JSON对象。"
            if remaining
            else "信息足够时输出final；否则继续调用工具。只输出JSON对象。"
        )
        messages.extend(
            [
                {
                    "role": "assistant",
                    "content": json.dumps(action, ensure_ascii=False, separators=(",", ":")),
                },
                {
                    "role": "user",
                    "content": "Observation: "
                    + json.dumps(
                        _observation_for_model(observation),
                        ensure_ascii=False,
                        separators=(",", ":"),
                    )
                    + "\n"
                    + next_hint,
                },
            ]
        )

    elapsed = (time.perf_counter() - started) * 1000
    missing = [name for name in required_tools if name not in called_tools]
    if not missing and _has_successful_observation(trace):
        return ReactResult(
            question,
            _answer_from_observations(trace, question),
            "completed",
            max_steps,
            elapsed,
            trace,
        )
    return ReactResult(question, "达到最大步骤数，智能体已安全停止。", "max_steps", max_steps, elapsed, trace)
