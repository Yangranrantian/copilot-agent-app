# Copilot Agent App

基于 LangGraph 和 CopilotKit 的 AI Agent 应用，支持对话、工具调用和状态管理。

## 🌟 特性

- **LangGraph**: 状态图框架管理 Agent 工作流
- **CopilotKit**: AI 助手 UI 组件集成
- **FastAPI**: 高性能异步后端 API
- **工具调用**: 支持多种工具（搜索、计算器、天气查询）
- **状态管理**: 完整的对话状态和上下文管理

## 📁 项目结构

```
copilot-agent-app/
├── README.md                    # 项目说明
├── pyproject.toml              # 项目配置
├── requirements.txt            # 依赖列表
├── .env.example               # 环境变量示例
├── src/
│   ├── __init__.py
│   ├── agent/
│   │   ├── __init__.py
│   │   ├── graph.py           # LangGraph 状态图定义
│   │   ├── nodes.py           # 节点函数
│   │   ├── tools.py           # 工具定义
│   │   └── state.py           # 状态定义
│   ├── api/
│   │   ├── __init__.py
│   │   └── main.py            # FastAPI 应用
│   └── utils/
│       ├── __init__.py
│       └── helpers.py         # 工具函数
└── tests/
    ├── __init__.py
    ├── test_graph.py          # 图测试
    └── test_tools.py          # 工具测试
```

## 🚀 快速开始

### 1. 安装依赖

```bash
# 使用 pip
pip install -r requirements.txt

# 或使用 poetry
poetry install
```

### 2. 配置环境变量

```bash
# 复制环境变量示例
cp .env.example .env

# 编辑 .env 文件，填入你的 API Key
# OPENAI_API_KEY=your_api_key_here
```

### 3. 运行服务

```bash
# 启动 FastAPI 服务
uvicorn src.api.main:app --reload

# 或直接运行
python -m src.api.main
```

服务将在 `http://localhost:8000` 启动。

### 4. 访问 API 文档

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 📡 API 端点

### POST /chat
处理聊天消息

**请求示例:**
```json
{
  "message": "帮我计算 23 * 45",
  "session_id": "user_123"
}
```

**响应示例:**
```json
{
  "response": "23 * 45 = 1035",
  "tools_used": ["calculator"],
  "session_id": "user_123"
}
```

### GET /tools
列出所有可用工具

**响应示例:**
```json
{
  "tools": [
    {
      "name": "calculator",
      "description": "执行数学计算"
    },
    {
      "name": "search",
      "description": "搜索网络信息"
    },
    {
      "name": "weather",
      "description": "查询天气信息"
    }
  ]
}
```

## 🛠️ 可用工具

1. **Calculator (计算器)**: 执行数学运算
2. **Search (搜索)**: 搜索网络信息
3. **Weather (天气)**: 查询指定城市的天气

## 🧪 运行测试

```bash
# 运行所有测试
pytest

# 运行特定测试
pytest tests/test_tools.py

# 带覆盖率报告
pytest --cov=src tests/
```

## 🔧 开发模式

### 无 API Key 测试

项目支持在没有 API Key 的情况下运行测试：

```bash
# 使用模拟模式
export MOCK_LLM=true
pytest
```

### 代码格式化

```bash
# 格式化代码
black src/ tests/

# 类型检查
mypy src/

# 代码检查
ruff check src/
```

## 📦 依赖说明

### 核心依赖
- `langgraph`: 状态图框架
- `langchain`: LLM 应用框架
- `langchain-openai`: OpenAI 集成
- `fastapi`: Web 框架
- `uvicorn`: ASGI 服务器

### 开发依赖
- `pytest`: 测试框架
- `pytest-asyncio`: 异步测试支持
- `black`: 代码格式化
- `mypy`: 类型检查
- `ruff`: 代码检查

## 🏗️ 架构说明

### Agent 工作流

```
用户输入 → 意图识别 → 工具选择 → 工具执行 → 生成回复
    ↓                                         ↓
  状态管理 ← ← ← ← ← ← ← ← ← ← ← ← ← ← ← ← ← 
```

### 状态管理

Agent 使用 LangGraph 的状态图管理对话流程：

1. **接收消息**: 解析用户输入
2. **意图识别**: 判断是否需要使用工具
3. **工具调用**: 执行相应的工具
4. **生成回复**: 基于结果生成自然语言回复

## 📝 环境变量

| 变量名 | 说明 | 必需 |
|--------|------|------|
| `OPENAI_API_KEY` | OpenAI API 密钥 | 是 |
| `MODEL_NAME` | 使用的模型名称 | 否（默认: gpt-3.5-turbo） |
| `MOCK_LLM` | 是否使用模拟 LLM | 否 |
| `LOG_LEVEL` | 日志级别 | 否（默认: INFO） |

## 🤝 贡献指南

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 🔗 相关链接

- [LangGraph 文档](https://github.com/langchain-ai/langgraph)
- [CopilotKit 文档](https://github.com/CopilotKit/CopilotKit)
- [FastAPI 文档](https://fastapi.tiangolo.com/)
- [LangChain 文档](https://python.langchain.com/)
