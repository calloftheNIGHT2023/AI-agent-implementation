from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field


class TaskType(str, Enum):
    CALCULATION = "calculation"
    RESEARCH = "research"
    WRITING = "writing"
    SYNTHESIS = "synthesis"


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, description="用户输入")
    session_id: str = Field(default="default", min_length=1, description="会话标识")


class SubTask(BaseModel):
    id: str
    title: str
    task_type: TaskType
    input_text: str
    depends_on: list[str] = Field(default_factory=list)


class AgentResult(BaseModel):
    task_id: str
    agent_name: str
    task_type: TaskType
    output: str


class SessionTurn(BaseModel):
    role: str
    content: str


class SessionTranscript(BaseModel):
    session_id: str
    turns: list[SessionTurn]


class ChatResponse(BaseModel):
    session_id: str
    answer: str
    subtasks: list[SubTask]
    agent_results: list[AgentResult]
    mode: str
