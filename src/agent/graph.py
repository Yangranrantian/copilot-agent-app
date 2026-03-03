"""
Agent Graph
定义 Agent 的简化工作流（不依赖 langgraph）
"""

from typing import Dict, Any, List
from .state import AgentState, create_initial_state
from .tools import create_tools


def create_agent_graph():
    """
    创建 Agent 工作流（简化版）
    
    Returns:
        AgentGraph 实例
    """
    return AgentGraph()


class AgentGraph:
    """简化版 Agent 图"""
    
    def __init__(self):
        self.tools = create_tools()
    
    def compile(self):
        """编译图（返回自身）"""
        return self
    
    def invoke(self, state: AgentState) -> AgentState:
        """
        运行 Agent
        
        Args:
            state: 初始状态
            
        Returns:
            最终状态
        """
        # 简化流程：分析 -> 执行工具（如果需要）-> 生成回复
        message = state["messages"][0] if state["messages"] else ""
        
        # 检查是否需要使用工具
        tool_result = None
        for tool in self.tools:
            if tool.name.lower() in message.lower():
                try:
                    tool_result = tool.run(message)
                    state["tools_to_use"].append(tool.name)
                except Exception as e:
                    tool_result = f"Tool error: {str(e)}"
                break
        
        # 生成回复
        if tool_result:
            response = f"[Tool Result] {tool_result}"
        else:
            response = f"I received your message: {message}"
        
        state["messages"].append(response)
        return state


def run_agent(message: str) -> dict:
    """
    运行 Agent 处理消息
    
    Args:
        message: 用户输入消息
        
    Returns:
        包含回复的字典
    """
    graph = create_agent_graph()
    initial_state = create_initial_state(message)
    result = graph.invoke(initial_state)
    
    return {
        "response": result["messages"][-1] if result["messages"] else "",
        "tools_used": result["tools_to_use"],
        "full_state": result
    }
