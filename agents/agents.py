from __future__ import annotations

from abc import ABC, abstractmethod

from agents.models import AgentResult, SubTask, TaskType
from agents.tools import Tools


class BaseAgent(ABC):
    agent_name = "base-agent"
    task_type: TaskType

    def __init__(self, tools: Tools):
        self.tools = tools

    @abstractmethod
    async def run(self, task: SubTask, dependency_context: str = "") -> AgentResult:
        raise NotImplementedError


class CalculatorAgent(BaseAgent):
    agent_name = "calculator-agent"
    task_type = TaskType.CALCULATION

    async def run(self, task: SubTask, dependency_context: str = "") -> AgentResult:
        output = await self.tools.calculate(task.input_text)
        return AgentResult(
            task_id=task.id,
            agent_name=self.agent_name,
            task_type=task.task_type,
            output=output,
        )


class ResearchAgent(BaseAgent):
    agent_name = "research-agent"
    task_type = TaskType.RESEARCH

    async def run(self, task: SubTask, dependency_context: str = "") -> AgentResult:
        output = await self.tools.search(task.input_text)
        return AgentResult(
            task_id=task.id,
            agent_name=self.agent_name,
            task_type=task.task_type,
            output=output,
        )


class WriterAgent(BaseAgent):
    agent_name = "writer-agent"
    task_type = TaskType.WRITING

    async def run(self, task: SubTask, dependency_context: str = "") -> AgentResult:
        output = await self.tools.generate_document(
            topic=task.input_text,
            fmt="markdown",
            context=dependency_context,
        )
        return AgentResult(
            task_id=task.id,
            agent_name=self.agent_name,
            task_type=task.task_type,
            output=output,
        )


class SynthesizerAgent(BaseAgent):
    agent_name = "synthesizer-agent"
    task_type = TaskType.SYNTHESIS

    async def run(self, task: SubTask, dependency_context: str = "") -> AgentResult:
        output = await self.tools.generate_document(
            topic=f"请针对以下需求给出综合回应：{task.input_text}",
            fmt="markdown",
            context=dependency_context,
        )
        return AgentResult(
            task_id=task.id,
            agent_name=self.agent_name,
            task_type=task.task_type,
            output=output,
        )
