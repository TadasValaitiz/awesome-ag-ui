# Awesome AG-UI Monorepo

A full-stack monorepo demonstrating the AG-UI protocol with LangGraph agents and React frontend.

## Project Structure

```
awesome-ag-ui/
├── backend/           # Python backend with LangGraph agents
│   ├── agents/       # LangGraph agent implementations
│   ├── api/          # FastAPI endpoints
│   └── pyproject.toml
├── frontend/         # React frontend with AG-UI components
│   ├── src/
│   └── package.json
└── docs/            # Documentation
```

## Tech Stack

### Backend
- Python 3.12.11
- LangGraph for agent orchestration
- FastAPI for HTTP endpoints
- AG-UI protocol (`ag-ui-langgraph`)
- uv for package management

### Frontend
- React with TypeScript
- AG-UI React SDK
- shadcn/ui components
- Vite for bundling

## Quick Start

### Backend Setup

```bash
cd backend
uv sync
uv run uvicorn api.main:app --reload
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

## Features

- Multiple example LangGraph agents
- Real-time streaming chat interface
- Multiple UI layouts and components
- OpenAI integration
- State synchronization with AG-UI protocol

## Documentation

See the [docs](./docs) directory for detailed documentation:
- [Architecture Overview](./docs/architecture.md)
- [Backend Guide](./docs/backend.md)
- [Frontend Guide](./docs/frontend.md)
- [AG-UI Protocol](./docs/ag-ui-protocol.md)

## License

MIT
