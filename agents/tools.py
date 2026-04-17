from __future__ import annotations

import ast
import operator
from typing import Any

from agents.llm import BaseLLMClient


class Tools:
    _OPERATORS: dict[type[ast.AST], Any] = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
    }

    def __init__(self, llm_client: BaseLLMClient):
        self.llm_client = llm_client

    async def calculate(self, expression: str) -> str:
        try:
            result = self._eval_expr(ast.parse(expression, mode="eval").body)
        except Exception as exc:
            raise ValueError(f"无法计算表达式 `{expression}`: {exc}") from exc
        return f"表达式 `{expression}` 的结果为 {result}。"

    async def search(self, query: str) -> str:
        knowledge_base = {
            "python": "Python 适合快速开发与数据处理，工业场景中常用 FastAPI、Pydantic、Celery、SQLAlchemy。",
            "多agent": "多 Agent 系统通常由规划、路由、执行、监督和汇总几个角色组成，并依赖清晰的任务协议。",
            "工业化": "工程化重点包括配置管理、可观测性、错误隔离、测试、接口稳定性和可替换的模型网关。",
        }
        hits = [value for key, value in knowledge_base.items() if key.lower() in query.lower()]
        if not hits:
            hits = [
                "未命中内置知识库，当前返回的是离线摘要。",
                "建议接入检索增强模块，把搜索结果与向量知识库统一纳入工具层。",
            ]
        return "\n".join(hits)

    async def generate_document(self, topic: str, fmt: str, context: str = "") -> str:
        system_prompt = (
            "你是多 Agent 系统中的文档生成代理，需要产出结构化、正式、偏工程化的技术说明。"
        )
        user_prompt = (
            f"请输出一份 {fmt} 文档，主题是：{topic}。\n"
            f"可参考上下文：{context or '无'}\n"
            "内容要求突出工业化、多 Agent 协作、模块职责、可扩展性和风险控制。"
        )
        return self.llm_client.complete(system_prompt=system_prompt, user_prompt=user_prompt)

    def _eval_expr(self, node: ast.AST) -> float:
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in self._OPERATORS:
            left = self._eval_expr(node.left)
            right = self._eval_expr(node.right)
            return self._OPERATORS[type(node.op)](left, right)
        if isinstance(node, ast.UnaryOp) and type(node.op) in self._OPERATORS:
            operand = self._eval_expr(node.operand)
            return self._OPERATORS[type(node.op)](operand)
        raise ValueError(f"不支持的表达式节点: {type(node).__name__}")
