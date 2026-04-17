from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from agents.config import get_settings
from agents.control_center import ControlCenter
from agents.models import ChatRequest, ChatResponse, SessionTranscript


settings = get_settings()
control_center = ControlCenter(settings=settings)


@asynccontextmanager
async def lifespan(_: FastAPI):
    control_center.initialize()
    yield


app = FastAPI(
    title=settings.app_name,
    description="基于自然语言模型的多 Agent 交互设计与实现示例，包含任务分解、角色协同、工具调用与会话持久化。",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allow_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="templates"), name="static")


@app.get("/", response_class=FileResponse)
async def index() -> FileResponse:
    return FileResponse("templates/index.html")


@app.get("/health")
async def healthcheck() -> dict[str, str]:
    return {"status": "ok", "mode": control_center.runtime_mode}


@app.post("/api/v1/chat", response_model=ChatResponse)
async def process_message(request: ChatRequest) -> ChatResponse:
    return await control_center.process_message(
        message=request.message,
        session_id=request.session_id,
    )


@app.get("/api/v1/sessions/{session_id}", response_model=SessionTranscript)
async def get_session(session_id: str) -> SessionTranscript:
    return control_center.get_session_transcript(session_id)


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
