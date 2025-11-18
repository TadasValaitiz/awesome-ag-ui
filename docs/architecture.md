# Architecture Overview

## System Architecture

This monorepo demonstrates a full-stack implementation of the AG-UI protocol with LangGraph agents and a React frontend.

```
┌─────────────────────────────────────────────────────┐
│                   React Frontend                     │
│  ┌──────────────┐  ┌──────────────┐  ┌───────────┐ │
│  │  Full Page   │  │   Sidebar    │  │   Split   │ │
│  │   Layout     │  │    Layout    │  │  Layout   │ │
│  └──────────────┘  └──────────────┘  └───────────┘ │
│            CopilotKit (AG-UI Client)                │
└──────────────────────┬──────────────────────────────┘
                       │ HTTP/SSE
                       │ AG-UI Protocol
┌──────────────────────▼──────────────────────────────┐
│              FastAPI Backend (Port 8000)             │
│  ┌──────────────────────────────────────────────┐   │
│  │        AG-UI LangGraph Integration           │   │
│  └──────────────────────────────────────────────┘   │
│  ┌──────────┐  ┌──────────┐  ┌──────────────┐      │
│  │   Chat   │  │ Research │  │     Task     │      │
│  │  Agent   │  │  Agent   │  │    Agent     │      │
│  └──────────┘  └──────────┘  └──────────────┘      │
│           LangGraph State Graphs                     │
└──────────────────────┬──────────────────────────────┘
                       │
                       │ API Calls
┌──────────────────────▼──────────────────────────────┐
│                OpenAI GPT-4o / GPT-4o-mini          │
└─────────────────────────────────────────────────────┘
```

## Components

### Frontend (React + TypeScript)

**Technology Stack:**
- React 19
- TypeScript
- Vite (build tool)
- Tailwind CSS (styling)
- CopilotKit (AG-UI React SDK)
- shadcn/ui patterns

**Key Features:**
- Three distinct layouts (Full Page, Sidebar, Split)
- Real-time streaming chat interface
- Dynamic agent switching
- Responsive design
- Component showcase

**File Structure:**
```
frontend/
├── src/
│   ├── components/
│   │   ├── LayoutSelector.tsx    # Layout switcher
│   │   ├── AgentSelector.tsx     # Agent switcher
│   │   └── ComponentShowcase.tsx # Feature showcase
│   ├── layouts/
│   │   ├── FullPageLayout.tsx    # Full-screen chat
│   │   ├── SidebarLayout.tsx     # Sidebar with content
│   │   └── SplitLayout.tsx       # Side-by-side view
│   ├── lib/
│   │   └── utils.ts              # Utility functions
│   ├── App.tsx                   # Main application
│   └── index.css                 # Global styles
└── package.json
```

### Backend (Python + LangGraph)

**Technology Stack:**
- Python 3.12.11
- FastAPI (web framework)
- LangGraph (agent orchestration)
- LangChain (LLM framework)
- OpenAI (LLM provider)
- AG-UI LangGraph integration

**Key Features:**
- Three specialized agents
- Server-sent events streaming
- Tool execution support
- State management
- Auto-generated API documentation

**File Structure:**
```
backend/
├── agents/
│   ├── chat_agent.py       # Conversational agent
│   ├── research_agent.py   # Research & analysis agent
│   └── task_agent.py       # Task planning agent
├── api/
│   └── main.py             # FastAPI application
├── utils/                  # Utility modules
├── pyproject.toml          # Dependencies
└── .env                    # Environment variables
```

## Communication Protocol

### AG-UI Protocol Flow

1. **Client Connects**: React app connects to FastAPI endpoint via CopilotKit
2. **Request Sent**: User message sent as HTTP POST
3. **Stream Established**: Server returns SSE stream
4. **Events Flow**: Agent emits AG-UI events:
   - `thinking` - Agent reasoning
   - `tool_call` - Tool execution
   - `message` - Response chunks
   - `state` - State updates
5. **UI Updates**: CopilotKit renders events in real-time

### Event Types

```typescript
// Message events
interface MessageEvent {
  type: 'message'
  content: string
  role: 'user' | 'assistant'
}

// Tool call events
interface ToolCallEvent {
  type: 'tool_call'
  tool: string
  args: Record<string, any>
}

// State events
interface StateEvent {
  type: 'state'
  updates: Record<string, any>
}
```

## Agent Architecture

### Chat Agent
- **Purpose**: General conversation
- **Model**: GPT-4o-mini
- **Features**: Simple Q&A, explanations
- **State**: Messages only

### Research Agent
- **Purpose**: Research and analysis
- **Model**: GPT-4o
- **Features**: Web search, data analysis
- **Tools**:
  - `web_search()` - Search capability
  - `analyze_data()` - Data processing
- **State**: Messages + tool results

### Task Agent
- **Purpose**: Planning and execution
- **Model**: GPT-4o
- **Features**: Task breakdown, execution tracking
- **Tools**:
  - `create_task_plan()` - Generate plans
  - `execute_task()` - Run tasks
  - `get_task_status()` - Check progress
- **State**: Messages + current plan + task status

## Deployment Considerations

### Development
- Backend: `uv run uvicorn api.main:app --reload`
- Frontend: `npm run dev`
- CORS enabled for localhost

### Production
- Environment variables properly secured
- CORS configured for production domains
- API rate limiting
- Monitoring and logging
- Database for persistent state (optional)

## Scalability

The architecture supports:
- Horizontal scaling of FastAPI workers
- Multiple concurrent agent sessions
- Stateless request handling
- Optional Redis for session storage
- Load balancing across instances
