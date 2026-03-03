"""
Agent State Definition
定义 Agent 的状态结构（简化版）
"""

from typing import List, Any, Optional
try:
    from typing import TypedDict
except ImportError:
    from typing_extensions import TypedDict


class AgentState(TypedDict):
    """
    Agent 状态定义
    
    Attributes:
        messages: 对话消息列表
        tools_to_use: 需要使用的工具列表
        current_task: 当前任务描述
        context: 额外的上下文信息
    """
    messages: List[str]
    tools_to_use: List[str]
    current_task: str
    context: dict


def create_initial_state(message: str) -> AgentState:
    """
    创建初始状态
    
    Args:
        message: 用户输入的初始消息
        
    Returns:
        初始化的 AgentState
    """
    return AgentState(
        messages=[message],
        tools_to_use=[],
        current_task=message,
        context={}
    )


def reset_state(state: AgentState) -> AgentState:
    """
    重置状态（保留消息历史）
    
    Args:
        state: 当前状态
        
    Returns:
        重置后的状态
    """
    return AgentState(
        messages=state["messages"],
        tools_to_use=[],
        current_task="",
        context={}
    )
