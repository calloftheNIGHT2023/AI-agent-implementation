from __future__ import annotations

import json
import logging
import urllib.error
import urllib.request
from abc import ABC, abstractmethod

from agents.config import Settings


logger = logging.getLogger(__name__)


class BaseLLMClient(ABC):
    @abstractmethod
    def complete(self, system_prompt: str, user_prompt: str) -> str:
        raise NotImplementedError


class MockLLMClient(BaseLLMClient):
    def complete(self, system_prompt: str, user_prompt: str) -> str:
        return (
            "当前运行在本地演示模式，没有调用外部模型。\n"
            f"任务说明：{system_prompt}\n"
            f"用户需求：{user_prompt}\n"
            "建议在接入真实模型后，让规划、写作和总结三个环节共享统一提示词与审计日志。"
        )


class OpenAICompatibleLLMClient(BaseLLMClient):
    def __init__(self, settings: Settings):
        self._api_key = settings.openai_api_key
        self._base_url = settings.openai_base_url.rstrip("/")
        self._model = settings.openai_model

    def complete(self, system_prompt: str, user_prompt: str) -> str:
        payload = {
            "model": self._model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.2,
        }
        request = urllib.request.Request(
            url=f"{self._base_url}/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self._api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                body = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="ignore")
            raise RuntimeError(f"LLM request failed: {detail}") from exc
        except urllib.error.URLError as exc:
            raise RuntimeError(f"LLM request failed: {exc.reason}") from exc

        return body["choices"][0]["message"]["content"]


class ResilientLLMClient(BaseLLMClient):
    def __init__(self, primary: BaseLLMClient, fallback: BaseLLMClient):
        self._primary = primary
        self._fallback = fallback

    def complete(self, system_prompt: str, user_prompt: str) -> str:
        try:
            return self._primary.complete(system_prompt=system_prompt, user_prompt=user_prompt)
        except Exception as exc:
            logger.warning("Primary LLM failed, switching to fallback mode: %s", exc)
            return self._fallback.complete(system_prompt=system_prompt, user_prompt=user_prompt)


def build_llm_client(settings: Settings) -> BaseLLMClient:
    fallback = MockLLMClient()
    if settings.openai_api_key:
        return ResilientLLMClient(OpenAICompatibleLLMClient(settings), fallback)
    return fallback
