# 教学说明：本文件用于把可选编排框架封装为普通客户端可调用的 FastAPI 服务。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""把可选编排框架封装为普通客户端可调用的 FastAPI 服务。"""

from __future__ import annotations

import os
import json
import socket
from typing import Literal
from urllib.error import URLError
from urllib.request import urlopen

import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from course_paths import API_KEY, MODEL_BASE_URL, MODEL_NAME, PROJECT_DIR
from llm_client import OpenAICompatibleModel, ScriptedModel
from project_scenario import summarize_history
from project_tools import ProjectTools
from workflow_runner import FrameworkName, run_workflow


class AgentRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
    # 每次请求默认恢复统一初始版本，使不同学生和不同框架的调用互不影响。
    reset_project: bool = True
    framework: FrameworkName = "langgraph"


class AgentResponse(BaseModel):
    success: bool
    framework: FrameworkName
    status: str
    answer: str
    steps: int
    tools_used: list[str]
    process: list[str]


def create_app(backend: Literal["live", "scripted"] = "live") -> FastAPI:
    app = FastAPI(title="Week 14 Dual-Framework Agent API", version="2.0")

    @app.get("/health")
    def health() -> dict:
        return {
            "status": "ok",
            "backend": backend,
            "frameworks": ["langchain", "langgraph"],
            "model_base_url": MODEL_BASE_URL if backend == "live" else None,
            "model_name": MODEL_NAME if backend == "live" else "ScriptedModel",
        }

    @app.post("/agent/invoke", response_model=AgentResponse)
    def invoke_agent(request: AgentRequest) -> AgentResponse:
        if request.reset_project:
            from reset_sample_project import reset_project

            reset_project()
        model = (
            OpenAICompatibleModel(MODEL_BASE_URL, MODEL_NAME, API_KEY)
            if backend == "live"
            else ScriptedModel()
        )
        try:
            result = run_workflow(
                request.framework, model, ProjectTools(PROJECT_DIR), request.message, max_steps=8
            )
        except Exception as exc:
            raise HTTPException(status_code=502, detail=f"Agent 执行失败：{exc}") from exc
        tools_used = [
            item["tool"]
            for item in result["history"]
            if item.get("kind") == "observation"
        ]
        return AgentResponse(
            success=result["status"] == "completed",
            framework=request.framework,
            status=result["status"],
            answer=result["answer"],
            steps=result["step"],
            tools_used=tools_used,
            process=summarize_history(result["history"]),
        )

    return app


BACKEND = os.environ.get("WEEK14_AGENT_BACKEND", "live").lower()
if BACKEND not in {"live", "scripted"}:
    raise ValueError("WEEK14_AGENT_BACKEND 只能是 live 或 scripted")
app = create_app(BACKEND)  # uvicorn 导入时使用


def _port_is_listening(host: str = "127.0.0.1", port: int = 8010) -> bool:
    """检查端口是否已有监听者，避免直接得到难懂的套接字错误。"""
    try:
        with socket.create_connection((host, port), timeout=0.5):
            return True
    except OSError:
        return False


def _existing_week14_api() -> bool:
    """确认8010上的现有服务是否就是本周Agent API。"""
    try:
        with urlopen("http://127.0.0.1:8010/health", timeout=1.5) as response:
            payload = json.loads(response.read().decode("utf-8"))
        return payload.get("frameworks") == ["langchain", "langgraph"]
    except (OSError, URLError, ValueError, json.JSONDecodeError):
        return False


if __name__ == "__main__":
    if _port_is_listening():
        if _existing_week14_api():
            print("8010端口上的第十四周Agent API已经在运行，无需重复启动。")
            print("请保持原服务运行，并在终端三执行step04_api_client.py。")
            raise SystemExit(0)
        raise SystemExit(
            "8010端口已被其他程序占用。请先用浏览器访问"
            "http://127.0.0.1:8010/health确认服务，或查明占用进程后再启动。"
        )
    print("正在终端二启动第十四周Agent API：http://127.0.0.1:8010")
    print("启动后请保持本终端运行，并在终端三发送客户端请求。")
    uvicorn.run(app, host="127.0.0.1", port=8010, log_level="info")
