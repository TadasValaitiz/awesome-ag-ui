# Backend Guide

## Overview

The backend is a Python application using FastAPI and LangGraph to provide AI agents via the AG-UI protocol.

## Setup

### Prerequisites
- Python 3.12.11
- uv package manager

### Installation

```bash
cd backend
uv sync
```

This will install all dependencies including:
- FastAPI
- LangGraph
- LangChain
- OpenAI SDK
- AG-UI LangGraph integration

### Environment Variables

The `.env` file is already configured with the OpenAI API key:

```bash
OPENAI_API_KEY=sk-proj-...
```

For production, use environment-specific configuration.

## Running the Server

### Development Mode

```bash
# Using uvicorn directly
uv run uvicorn api.main:app --reload --host 0.0.0.0 --port 8000

# Or using the main.py entry point
uv run python main.py
```

The server will start on `http://localhost:8000`

### Production Mode

```bash
uv run uvicorn api.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API Endpoints

### Core Endpoints

#### `GET /`
Returns API information and available agents.

**Response:**
```json
{
  "name": "AG-UI LangGraph Backend",
  "version": "1.0.0",
  "agents": [
    {
      "name": "Chat Agent",
      "endpoint": "/agent/chat",
      "description": "Simple conversational agent for Q&A and discussion"
    },
    ...
  ]
}
```

#### `GET /health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy"
}
```

#### `GET /docs`
Interactive API documentation (Swagger UI).

### Agent Endpoints

All agent endpoints follow the AG-UI protocol specification.

#### `POST /agent/chat`
Chat with the conversational agent.

#### `POST /agent/research`
Interact with the research agent (web search & analysis).

#### `POST /agent/task`
Use the task planning agent.

**Request Format:**
```json
{
  "messages": [
    {
      "role": "user",
      "content": "Hello!"
    }
  ]
}
```

**Response:**
Server-sent events stream with AG-UI events.

## Agent Details

### Chat Agent

**File:** `agents/chat_agent.py`

**Purpose:** General conversation and Q&A

**Model:** GPT-4o-mini (fast and cost-effective)

**State:**
```python
class ChatState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]
```

**Graph Structure:**
```
Entry → chat_node → END
```

**Example Usage:**
```python
from agents import create_chat_agent

agent = create_chat_agent()
result = agent.invoke({
    "messages": [HumanMessage(content="Hello!")]
})
```

### Research Agent

**File:** `agents/research_agent.py`

**Purpose:** Research and analysis with tools

**Model:** GPT-4o (more capable for complex tasks)

**Tools:**
- `web_search(query: str)` - Search the web
- `analyze_data(data: str)` - Analyze data

**State:**
```python
class ResearchState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]
```

**Graph Structure:**
```
Entry → research_node → [continue] → tools → research_node
                      → [end] → END
```

**Example Usage:**
```python
from agents import create_research_agent

agent = create_research_agent()
result = agent.invoke({
    "messages": [HumanMessage(content="Research AI trends")]
})
```

### Task Agent

**File:** `agents/task_agent.py`

**Purpose:** Task planning and execution

**Model:** GPT-4o

**Tools:**
- `create_task_plan(goal: str)` - Generate task plans
- `execute_task(task_id: int, task_description: str)` - Execute tasks
- `get_task_status(task_id: int)` - Check task status

**State:**
```python
class TaskState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]
    current_plan: str
```

**Graph Structure:**
```
Entry → planner_node → [continue] → tools → planner_node
                     → [end] → END
```

**Example Usage:**
```python
from agents import create_task_agent

agent = create_task_agent()
result = agent.invoke({
    "messages": [HumanMessage(content="Create a plan to build a web app")]
})
```

## Adding New Agents

1. **Create Agent File**

Create `agents/my_agent.py`:

```python
from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
import os

class MyState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]

def my_node(state: MyState) -> MyState:
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        api_key=os.getenv("OPENAI_API_KEY")
    )
    response = llm.invoke(state["messages"])
    return {"messages": [response]}

def create_my_agent():
    workflow = StateGraph(MyState)
    workflow.add_node("my_node", my_node)
    workflow.set_entry_point("my_node")
    workflow.add_edge("my_node", END)
    return workflow.compile()
```

2. **Export Agent**

Update `agents/__init__.py`:

```python
from .my_agent import create_my_agent

__all__ = ["...", "create_my_agent"]
```

3. **Add Endpoint**

Update `api/main.py`:

```python
from agents import create_my_agent

my_agent = create_my_agent()
add_langgraph_fastapi_endpoint(app, my_agent, "/agent/my")
```

## Testing

### Manual Testing

```bash
# Test health endpoint
curl http://localhost:8000/health

# Test agent endpoint
curl -X POST http://localhost:8000/agent/chat \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Hello!"}]}'
```

### Unit Tests

```bash
uv run pytest
```

## Troubleshooting

### Common Issues

**Issue:** Module import errors
```bash
# Solution: Ensure you're in the backend directory
cd backend
uv sync
```

**Issue:** OpenAI API errors
```bash
# Solution: Check API key in .env file
cat .env
```

**Issue:** Port already in use
```bash
# Solution: Change port or kill existing process
uv run uvicorn api.main:app --port 8001
```

## Performance Optimization

### Streaming Optimization
- Use `gpt-4o-mini` for simple tasks
- Implement caching for repeated queries
- Add request timeouts

### Resource Management
- Set max workers based on CPU cores
- Monitor memory usage
- Implement rate limiting

### Model Selection
- **Chat Agent**: `gpt-4o-mini` (fast, cheap)
- **Research Agent**: `gpt-4o` (capable, accurate)
- **Task Agent**: `gpt-4o` (planning requires reasoning)

## Security Best Practices

1. **API Keys**: Never commit `.env` to git
2. **CORS**: Configure allowed origins
3. **Rate Limiting**: Add request rate limits
4. **Input Validation**: Validate all user inputs
5. **Monitoring**: Log all agent interactions
