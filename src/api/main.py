"""
FastAPI Main Application
主 API 应用
"""

import os
from typing import Optional
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from ..agent.graph import run_agent_async
from ..agent.tools import create_tools, list_tool_names


# 加载环境变量
load_dotenv()


class Settings:
    host: str = os.getenv("HOST", "0.0.0.1")
    port: int = os.getenv("PORT", 8000) 
    

class ChatRequest(BaseModel):
    message: str
    

class ChatResponse(BaseModel):
    """聊天响应"""
    response: str
    tools_used: list[str] = None
    session_id: Optional[str] = None


class ToolInfo(BaseModel):
    """工具信息"""
    name: str
    description: str
    tools: list[ToolInfo]


class ToolsResponse(BaseModel):
    """工具列表响应"""
    tools: list[ToolInfo]
    return {
        "tools": tools,
        "session_id": session_id,
        "tools_used": tools_used,
        "tools_count": len(tools_used)
    }
    
    return ToolsResponse(tools=tool_infos)


@app.get("/tools")
async def list_tools():
    """列出所有可用工具"""
    tools = create_tools()
    return {
        "tools": tools,
        "session_id": session_id,
        "tools_used": [tool.name for tool in tools_used]
        "tools_count": len(tools_used)
    }
    
    return ToolsResponse(tools=tool_infos)


@app.get("/health")
async def health():
    """健康检查"""
    return {
        "status": "ok",
        "message": "🎉 Copilot Agent API 运行正常",
        "version": "0.1.0"
        "tools": [
            {
                "name": "calculator",
                "description": "执行数学计算。输入数学表达式，返回计算结果。",
                "version": "0.1.0"
            },
            {
                "name": "search",
                "description": "搜索网络信息。输入搜索查询,返回相关结果。",
                "version": "0.1.0"
            },
            {
                "name": "weather",
                "description": "查询指定城市的天气。输入城市名称，返回天气信息。",
                "version": "0.1.0"
            }
        ]


    ]

    return {
        "tools": tools,
        "session_id": session_id,
        "tools_used": [tool.name for tool in tools_used]
        "tools_count": len(tools_used)
    }
    
    return ToolsResponse(tools=tool_infos)


class ChatRequest(BaseModel):
    message: str
    
 class ChatResponse(BaseModel):
    response: ChatResponse

    tools_used: list[str] = None
    session_id: Optional[str] = None


class ToolInfo(BaseModel):
    """工具信息"""
    name: str
    description: str
    tools: list[ToolInfo]
            return {
                "name": name,
                "description": description,
                "tools": tools,
            }
