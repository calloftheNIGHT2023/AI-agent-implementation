from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel
from typing import Optional, Dict, Any
from agents.control_center import ControlCenter
import uvicorn
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 创建FastAPI应用
app = FastAPI(title="Agent System", description="基于事件驱动架构的轻量级Agent系统")

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载静态文件目录
app.mount("/templates", StaticFiles(directory="templates"), name="templates")

# 创建ControlCenter实例
control_center = ControlCenter()

class Message(BaseModel):
    message: str

@app.post("/process")
async def process_message(message: Message):
    try:
        print(f"收到消息: {message.message}")
        result = await control_center.process_message(message.message)
        print(f"处理结果: {result}")
        return {"response": result}
    except Exception as e:
        print(f"处理消息时出错: {str(e)}")
        return {"error": str(e)}

@app.get("/", response_class=FileResponse)
async def read_root():
    return FileResponse("templates/index.html")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True) 