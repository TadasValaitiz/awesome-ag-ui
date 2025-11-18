# Backend - LangGraph Agents with AG-UI Protocol

This backend provides LangGraph agents accessible via the AG-UI protocol.

## Features

- **Chat Agent** (`/agent/chat`): Simple conversational agent
- **Research Agent** (`/agent/research`): Web search and analysis capabilities
- **Task Agent** (`/agent/task`): Task planning and execution

## Setup

1. Install dependencies:
```bash
uv sync
```

2. Environment variables are already set in `.env`

3. Run the server:
```bash
uv run uvicorn api.main:app --reload
```

Or:
```bash
uv run python main.py
```

## API Endpoints

- `GET /` - API information and available agents
- `GET /health` - Health check
- `POST /agent/chat` - Chat agent endpoint
- `POST /agent/research` - Research agent endpoint
- `POST /agent/task` - Task agent endpoint
- `GET /docs` - Interactive API documentation

## Development

Format code:
```bash
uv run black .
uv run ruff check .
```

## AG-UI Protocol

All agent endpoints follow the AG-UI protocol specification, providing:
- Server-sent events (SSE) streaming
- Real-time state synchronization
- Tool execution visibility
- Structured message formatting
