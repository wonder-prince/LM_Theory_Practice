# ============================================================
# 文件作用：把计算器和网络搜索发布为可发现、可调用的 MCP 工具。
# 工具内部仍复用 tool_functions.py，不重复实现计算或联网逻辑。
# ============================================================

from __future__ import annotations

import json

from mcp.server.mcpserver import MCPServer

from tool_functions import safe_calculator, web_search


# 代码块一：创建工具服务器并填写名称、说明和版本。
server = MCPServer(
    "week13-tools",
    title="第十三周课程工具",
    description="通过MCP公开安全计算器与网络搜索。",
    version="1.0.0",
)


# 代码块二：用装饰器登记工具。客户端连接后会自动发现这些定义。
@server.tool(
    name="calculator",
    description="对明确的数学表达式进行精确计算。需要计算时使用，不用于查询事实。",
)
def calculator(expression: str) -> str:
    """计算四则运算、括号、幂和有限的常用数学函数。"""
    return json.dumps(safe_calculator(expression), ensure_ascii=False)


@server.tool(
    name="web_search",
    description="通过中文维基百科公开API搜索外部事实，返回标题、摘要和来源链接。",
)
def search(query: str, limit: int = 3) -> str:
    """搜索中文维基百科，limit范围为1至5。"""
    return json.dumps(web_search(query, limit), ensure_ascii=False)


if __name__ == "__main__":
    # 代码块三：使用标准输入输出传输 MCP 消息。
    server.run("stdio")
