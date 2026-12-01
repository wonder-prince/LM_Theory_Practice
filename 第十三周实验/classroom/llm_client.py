# ============================================================
# 文件作用：把不同模型服务包装成统一的 complete 接口。
# 主实验默认调用第十周部署的 learning-companion 0.5B 模型；
# Ollama 和脚本化模型分别用于备用运行与自动测试。
# ============================================================

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any

import requests


class LLMError(RuntimeError):
    pass


# 代码块一：可选的 Ollama 客户端，不是本周主实验默认后端。
@dataclass
class OllamaClient:
    model: str = "qwen2.5vl:3b-q4_K_M"
    endpoint: str = "http://127.0.0.1:11434/api/chat"
    timeout: float = 120.0

    async def complete(self, messages: list[dict[str, str]]) -> str:
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "format": "json",
            "options": {"temperature": 0, "seed": 2026, "num_predict": 256},
        }
        try:
            response = requests.post(self.endpoint, json=payload, timeout=self.timeout)
            response.raise_for_status()
            content = response.json().get("message", {}).get("content", "")
        except (requests.RequestException, ValueError) as exc:
            raise LLMError(f"Ollama调用失败：{exc}") from exc
        if not content.strip():
            raise LLMError("Ollama没有返回文本内容")
        return content


# 代码块二：调用第十周的 OpenAI 兼容接口，并保留可读的错误信息。
@dataclass
class OpenAICompatibleClient:
    endpoint: str
    model: str
    api_key: str = "EMPTY"
    timeout: float = 120.0

    async def complete(self, messages: list[dict[str, str]]) -> str:
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": 0,
            # 第十周服务把上下文限制为1024 token。ReAct每轮只需返回一个短JSON，
            # 因此限制生成长度，给系统提示、问题和Observation留出空间。
            "max_tokens": int(os.getenv("WEEK13_MAX_TOKENS", "64")),
        }
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        try:
            response = requests.post(self.endpoint, json=payload, headers=headers, timeout=self.timeout)
            response.raise_for_status()
            content = response.json()["choices"][0]["message"]["content"]
        except requests.HTTPError as exc:
            # 保留服务端给出的具体原因，例如上下文过长或模型名不存在，便于课堂排错。
            detail = response.text.strip().replace("\n", " ")[:600]
            raise LLMError(
                f"OpenAI兼容接口返回HTTP {response.status_code}：{detail or exc}"
            ) from exc
        except (requests.RequestException, KeyError, IndexError, ValueError) as exc:
            raise LLMError(f"OpenAI兼容接口调用失败：{exc}") from exc
        if not str(content).strip():
            raise LLMError("模型接口没有返回文本内容")
        return str(content)


# 代码块三：自动测试使用的固定响应模型，不需要启动真实模型服务。
class ScriptedLLM:
    def __init__(self, responses: list[str]):
        self.responses = list(responses)

    async def complete(self, messages: list[dict[str, str]]) -> str:
        del messages
        if not self.responses:
            raise LLMError("脚本化模型响应已经用完")
        return self.responses.pop(0)


# 代码块四：根据环境变量选择后端，默认返回微调后 0.5B 模型客户端。
def create_llm_from_env() -> Any:
    # 第十三周主实验默认复用第十周已经部署的微调后 0.5B 模型。
    # Ollama 仅保留为可选备用后端，不再默认使用第十一周的视觉模型。
    backend = os.getenv("WEEK13_LLM_BACKEND", "openai-compatible").lower()
    if backend == "ollama":
        return OllamaClient(
            model=os.getenv("OLLAMA_MODEL", "qwen2.5vl:3b-q4_K_M"),
            endpoint=os.getenv("OLLAMA_CHAT_URL", "http://127.0.0.1:11434/api/chat"),
        )
    if backend == "openai-compatible":
        return OpenAICompatibleClient(
            endpoint=os.getenv("OPENAI_COMPATIBLE_URL", "http://127.0.0.1:8000/v1/chat/completions"),
            model=os.getenv("OPENAI_COMPATIBLE_MODEL", "learning-companion"),
            api_key=os.getenv("OPENAI_COMPATIBLE_API_KEY", "EMPTY"),
        )
    raise ValueError("WEEK13_LLM_BACKEND只能是ollama或openai-compatible")
