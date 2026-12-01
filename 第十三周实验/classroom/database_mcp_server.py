# ============================================================
# 文件作用：把两个只读数据库函数发布为 MCP 工具。
# 服务器只负责工具登记和参数转交，SQL 仍集中在 database_tools.py。
# ============================================================

from __future__ import annotations

import json

from mcp.server.mcpserver import MCPServer

from database_tools import get_project_detail as query_project_detail
from database_tools import initialize_sample_database, search_projects as query_projects


# 代码块一：服务器启动前用 CSV 种子恢复统一 SQLite 数据库。
# 后续两个工具都只读查询 sample_projects.db，不直接读取 CSV。
initialize_sample_database()

server = MCPServer(
    "week13-project-database",
    title="第十三周项目示例数据库",
    description="通过MCP公开两个只读SQLite项目查询工具。",
    version="1.0.0",
)


# 代码块二：登记“筛选项目”和“读取详情”两个只读工具。
@server.tool(
    name="search_projects",
    description="按关键词、项目方向或状态筛选教师提供的项目样例，返回项目编号和摘要。",
)
def search_projects(keyword: str = "", direction: str = "", status: str = "", limit: int = 5) -> str:
    """筛选项目样例；limit范围为1至10。"""
    return json.dumps(query_projects(keyword, direction, status, limit), ensure_ascii=False)


@server.tool(
    name="get_project_detail",
    description="根据project_id读取一个项目的完整信息和下一里程碑。",
)
def get_project_detail(project_id: int) -> str:
    """读取指定项目编号的完整记录。"""
    return json.dumps(query_project_detail(project_id), ensure_ascii=False)


if __name__ == "__main__":
    # 代码块三：通过标准输入输出等待 MCP 客户端调用。
    server.run("stdio")
