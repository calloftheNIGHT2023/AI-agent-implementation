from __future__ import annotations

import re

from agents.models import AgentResult, SubTask, TaskType


class TaskDecomposer:
    def decompose_task(self, message: str) -> list[SubTask]:
        subtasks: list[SubTask] = []

        calc_expression = self._extract_expression(message)
        if calc_expression:
            subtasks.append(
                SubTask(
                    id="task-calc",
                    title="执行数值计算",
                    task_type=TaskType.CALCULATION,
                    input_text=calc_expression,
                )
            )

        if self._needs_research(message):
            subtasks.append(
                SubTask(
                    id="task-research",
                    title="补充背景信息",
                    task_type=TaskType.RESEARCH,
                    input_text=message,
                )
            )

        if self._needs_writing(message):
            depends_on = [task.id for task in subtasks]
            subtasks.append(
                SubTask(
                    id="task-writing",
                    title="生成正式文档",
                    task_type=TaskType.WRITING,
                    input_text=message,
                    depends_on=depends_on,
                )
            )

        if not subtasks:
            subtasks.append(
                SubTask(
                    id="task-synthesis",
                    title="直接综合回答",
                    task_type=TaskType.SYNTHESIS,
                    input_text=message,
                )
            )
        return subtasks

    def concatenate_results(self, results: list[AgentResult]) -> str:
        ordered_outputs = [f"[{result.agent_name}] {result.output}" for result in results]
        return "\n\n".join(ordered_outputs)

    def _extract_expression(self, message: str) -> str | None:
        match = re.search(r"([0-9\.\s\+\-\*\/\(\)]+)", message)
        if not match:
            return None
        expression = match.group(1).strip()
        return expression if any(op in expression for op in "+-*/") else None

    def _needs_research(self, message: str) -> bool:
        keywords = ("搜索", "研究", "分析", "比较", "调研", "最佳实践", "工业化", "多agent")
        return any(keyword.lower() in message.lower() for keyword in keywords)

    def _needs_writing(self, message: str) -> bool:
        keywords = ("文档", "报告", "方案", "设计", "实现", "生成", "总结")
        return any(keyword in message for keyword in keywords)
