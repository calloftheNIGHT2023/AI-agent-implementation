from __future__ import annotations

import logging

from agents.agents import CalculatorAgent, ResearchAgent, SynthesizerAgent, WriterAgent
from agents.config import Settings, get_settings
from agents.llm import build_llm_client
from agents.memory import ConversationRepository
from agents.models import AgentResult, ChatResponse, SessionTranscript, SubTask, TaskType
from agents.task_decomposer import TaskDecomposer
from agents.tools import Tools


logger = logging.getLogger(__name__)


class ControlCenter:
    def __init__(self, settings: Settings | None = None):
        self.settings = settings or get_settings()
        self.runtime_mode = "llm" if self.settings.openai_api_key else "mock"
        self.repository = ConversationRepository(self.settings.conversation_store)
        self.decomposer = TaskDecomposer()
        self.tools = Tools(llm_client=build_llm_client(self.settings))
        self.agents = {
            TaskType.CALCULATION: CalculatorAgent(self.tools),
            TaskType.RESEARCH: ResearchAgent(self.tools),
            TaskType.WRITING: WriterAgent(self.tools),
            TaskType.SYNTHESIS: SynthesizerAgent(self.tools),
        }

    def initialize(self) -> None:
        logging.basicConfig(
            level=getattr(logging, self.settings.log_level.upper(), logging.INFO),
            format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        )
        self.repository.initialize()

    async def process_message(self, message: str, session_id: str = "default") -> ChatResponse:
        self.repository.append_turn(session_id, "user", message)
        subtasks = self.decomposer.decompose_task(message)
        results: list[AgentResult] = []

        for task in subtasks:
            dependency_context = self._build_dependency_context(task, results)
            logger.info("Dispatching task %s to %s", task.id, task.task_type.value)
            result = await self.agents[task.task_type].run(task, dependency_context)
            results.append(result)

        answer = self._synthesize_final_answer(message, results)
        self.repository.append_turn(session_id, "assistant", answer)
        return ChatResponse(
            session_id=session_id,
            answer=answer,
            subtasks=subtasks,
            agent_results=results,
            mode=self.runtime_mode,
        )

    def get_session_transcript(self, session_id: str) -> SessionTranscript:
        return self.repository.get_session(session_id)

    def _build_dependency_context(self, task: SubTask, results: list[AgentResult]) -> str:
        if not task.depends_on:
            return ""
        dependency_results = [item for item in results if item.task_id in task.depends_on]
        return self.decomposer.concatenate_results(dependency_results)

    def _synthesize_final_answer(self, message: str, results: list[AgentResult]) -> str:
        if len(results) == 1:
            return results[0].output

        summary_lines = [
            "系统已按多 Agent 协作链路完成处理：",
            f"原始任务：{message}",
            "",
            self.decomposer.concatenate_results(results),
        ]
        return "\n".join(summary_lines)
