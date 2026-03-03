"""
Agent Nodes
定义 Agent 的节点函数（简化版）
"""

from typing import Dict, Any
from .state import AgentState
from .tools import create_tools, get_tool_by_name


def should_use_tools(state: AgentState) -> str:
    """
    路由函数：判断是否需要使用工具
    
    Args:
        state: 当前状态
        
    Returns:
        下一个节点名称
    """
    if state["tools_to_use"]:
        return "use_tools"
    return "generate_response"


def analyze_intent(state: AgentState) -> Dict[str, Any]:
    """
    节点：分析用户意图，决定使用哪些工具
    
    Args:
        state: 当前状态
        
    Returns:
        状态更新字典
    """
    message = state["current_task"].lower()
    tools_to_use = []
    
    # 简单的关键词匹配
    if any(keyword in message for keyword in ["计算", "乘", "除", "加", "减", "*", "/", "+", "-"]):
        tools_to_use.append("calculator")
    
    if any(keyword in message for keyword in ["搜索", "查找", "查询", "找"]):
        tools_to_use.append("search")
    
    if any(keyword in message for keyword in ["天气", "气温", "温度"]):
        tools_to_use.append("weather")
    
    return {
        "tools_to_use": tools_to_use,
        "context": {"analyzed": True}
    }


def execute_tools(state: AgentState) -> Dict[str, Any]:
    """
    节点：执行工具调用
    
    Args:
        state: 当前状态
        
    Returns:
        状态更新字典
    """
    tools = create_tools()
    results = []
    
    for tool_name in state["tools_to_use"]:
        tool = get_tool_by_name(tools, tool_name)
        if tool:
            try:
                result = tool.run(state["current_task"])
                results.append(f"{tool_name}: {result}")
            except Exception as e:
                results.append(f"{tool_name}: Error - {str(e)}")
    
    return {
        "messages": ["[Tool Results] " + " | ".join(results) if results else "No tools executed"],
        "tools_to_use": []
    }


def generate_response(state: AgentState, llm=None) -> Dict[str, Any]:
    """
    节点：生成最终回复
    
    Args:
        state: 当前状态
        llm: 可选的 LLM 实例
        
    Returns:
        状态更新字典
    """
    # 如果有工具结果，直接返回
    if len(state["messages"]) > 1:
        return {
            "messages": [state["messages"][-1]]
        }
    
    # 默认回复
    default_response = f"我收到了您的消息: {state['current_task']}"
    return {
        "messages": [default_response]
    }
