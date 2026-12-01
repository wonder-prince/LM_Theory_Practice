# ============================================================
# 文件作用：启动 MCP 工具服务器，发现工具并发送调用请求。
# 客户端只负责标准化通信，不决定“什么时候用哪个工具”。
# ============================================================

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

from mcp import Client
from mcp.client.stdio import StdioServerParameters


# ============================================================
# 代码块一：通过 stdio 建立和关闭 MCP 会话
# 服务器作为独立 Python 进程运行，客户端负责管理它的生命周期。
# ============================================================
class MCPToolProvider:
    def __init__(self, server_path: Path):
        self.server_path = Path(server_path).resolve()
        self._client: Client | None = None

    async def __aenter__(self) -> "MCPToolProvider":
        params = StdioServerParameters(
            command=sys.executable,
            args=["-s", str(self.server_path)],
            cwd=self.server_path.parent,
            encoding="utf-8",
            encoding_error_handler="replace",
        )
        self._client = Client(params, mode="auto", read_timeout_seconds=60)
        await self._client.__aenter__()
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        if self._client is not None:
            await self._client.__aexit__(exc_type, exc, tb)

    @property
    def session(self) -> Client:
        if self._client is None:
            raise RuntimeError("MCP客户端尚未连接")
        return self._client

    async def list_tools(self) -> list[dict[str, Any]]:
        # 代码块二：向服务器索取工具目录，并转换成 ReAct 可读取的统一格式。
        result = await self.session.list_tools()
        return [
            {
                "name": tool.name,
                "description": tool.description or "",
                "inputSchema": tool.input_schema,
            }
            for tool in result.tools
        ]

    async def call_tool(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        # 代码块三：发送工具名和参数，再把 MCP 返回内容还原成 Python 字典。
        result = await self.session.call_tool(name, arguments)
        structured = getattr(result, "structuredContent", None)
        if isinstance(structured, dict):
            return structured
        texts = [getattr(item, "text", "") for item in getattr(result, "content", [])]
        joined = "\n".join(text for text in texts if text)
        try:
            return json.loads(joined)
        except (TypeError, json.JSONDecodeError):
            return {"ok": not getattr(result, "isError", False), "content": joined}
