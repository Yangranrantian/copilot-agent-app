"""
Tool Definitions
定义 Agent 可用的工具（简化版，不依赖 langchain）
"""

from typing import List, Callable, Any
import re


class Tool:
    """简化版工具类"""
    
    def __init__(self, name: str, description: str, func: Callable):
        self.name = name
        self.description = description
        self.func = func
    
    def run(self, input_str: str) -> str:
        """执行工具"""
        return self.func(input_str)


def calculator(expression: str) -> str:
    """
    计算器工具：执行数学计算
    
    Args:
        expression: 数学表达式字符串
        
    Returns:
        计算结果字符串
    """
    try:
        clean_expr = re.sub(r'[^0-9+\-*/.() ]', '', expression)
        result = eval(clean_expr)
        return str(result)
    except Exception as e:
        return f"计算错误: {str(e)}"


def search(query: str) -> str:
    """
    搜索工具：搜索网络信息（模拟）
    
    Args:
        query: 搜索查询字符串
        
    Returns:
        搜索结果（模拟）
    """
    results = f"""搜索结果: 找到关于 "{query}" 的信息
    
1. {query} - 官方文档
   https://example.com/docs
   
2. {query} - 入门教程
   https://example.com/tutorial
   
3. {query} - 最佳实践
   https://example.com/best-practices

共找到 100 个相关结果。"""
    
    return results


def get_weather(city: str) -> str:
    """
    天气工具：查询指定城市的天气（模拟）
    
    Args:
        city: 城市名称
        
    Returns:
        天气信息（模拟）
    """
    weather_data = {
        "北京": "晴天, 温度: 15°C, 湿度: 45%",
        "上海": "多云, 温度: 18°C, 湿度: 60%",
        "深圳": "小雨, 温度: 22°C, 湿度: 80%",
        "广州": "晴天, 温度: 24°C, 湿度: 70%",
    }
    
    weather = weather_data.get(city, "晴天, 温度: 20°C, 湿度: 50%")
    return f"{city}天气: {weather}"


def create_tools() -> List[Tool]:
    """
    创建所有可用工具的列表
    
    Returns:
        工具列表
    """
    return [
        Tool(
            name="calculator",
            description="执行数学计算",
            func=calculator
        ),
        Tool(
            name="search",
            description="搜索网络信息",
            func=search
        ),
        Tool(
            name="weather",
            description="查询城市天气",
            func=get_weather
        )
    ]


def get_tool_by_name(tools: List[Tool], name: str) -> Any:
    """根据名称获取工具"""
    for tool in tools:
        if tool.name == name:
            return tool
    return None


def list_tool_names(tools: List[Tool]) -> List[str]:
    """列出所有工具名称"""
    return [tool.name for tool in tools]
