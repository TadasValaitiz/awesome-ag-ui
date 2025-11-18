# AG-UI Protocol

## Overview

AG-UI (Agent-User Interaction) is an open-source protocol that standardizes communication between AI agents and user-facing applications.

## Key Concepts

### Event-Based Communication

The protocol uses Server-Sent Events (SSE) for real-time streaming from agents to the frontend.

### Event Types

#### 1. Message Events

Text messages from the agent.

```typescript
{
  type: 'message',
  role: 'assistant',
  content: 'Hello! How can I help you?'
}
```

#### 2. Thinking Events

Agent's internal reasoning process.

```typescript
{
  type: 'thinking',
  content: 'Let me analyze this question...'
}
```

#### 3. Tool Call Events

When an agent uses a tool.

```typescript
{
  type: 'tool_call',
  tool: 'web_search',
  args: {
    query: 'latest AI trends'
  }
}
```

#### 4. Tool Result Events

Results from tool execution.

```typescript
{
  type: 'tool_result',
  tool: 'web_search',
  result: 'Search results: ...'
}
```

#### 5. State Events

State updates from the agent.

```typescript
{
  type: 'state',
  updates: {
    currentPlan: 'Step 1: Research...'
  }
}
```

## Protocol Flow

### 1. Client Initialization

```typescript
import { CopilotKit } from "@copilotkit/react-core"

<CopilotKit runtimeUrl="http://localhost:8000/agent/chat">
  <App />
</CopilotKit>
```

### 2. Request Format

```http
POST /agent/chat
Content-Type: application/json

{
  "messages": [
    {
      "role": "user",
      "content": "Hello!"
    }
  ]
}
```

### 3. Response Stream

```http
HTTP/1.1 200 OK
Content-Type: text/event-stream
Cache-Control: no-cache
Connection: keep-alive

data: {"type":"thinking","content":"Processing your request..."}

data: {"type":"message","role":"assistant","content":"Hello! How can I help?"}

data: [DONE]
```

## Implementation

### Backend (Python)

#### Basic Setup

```python
from fastapi import FastAPI
from ag_ui_langgraph import add_langgraph_fastapi_endpoint
from langgraph.graph import StateGraph

app = FastAPI()
graph = create_agent_graph()

# Add AG-UI endpoint
add_langgraph_fastapi_endpoint(app, graph, "/agent/chat")
```

#### Custom Event Emission

```python
from langgraph.graph import StateGraph

def agent_node(state):
    # Emit thinking event
    yield {"type": "thinking", "content": "Analyzing..."}

    # Process
    result = process(state)

    # Emit message
    yield {"type": "message", "content": result}

    return state
```

### Frontend (React)

#### CopilotChat Component

```typescript
import { CopilotChat } from "@copilotkit/react-ui"

<CopilotChat
  labels={{
    title: "Chat Agent",
    initial: "How can I help you?",
  }}
/>
```

#### CopilotSidebar Component

```typescript
import { CopilotSidebar } from "@copilotkit/react-ui"

<CopilotSidebar defaultOpen={true}>
  <YourContent />
</CopilotSidebar>
```

#### Custom Hooks

```typescript
import { useCopilotAction } from "@copilotkit/react-core"

useCopilotAction({
  name: "customAction",
  description: "Performs a custom action",
  handler: async ({ arg }) => {
    return "Action result"
  },
})
```

## Message Format

### User Message

```typescript
{
  role: "user",
  content: "What is AI?"
}
```

### Assistant Message

```typescript
{
  role: "assistant",
  content: "AI stands for Artificial Intelligence..."
}
```

### System Message

```typescript
{
  role: "system",
  content: "You are a helpful assistant."
}
```

## Tool Integration

### Defining Tools

```python
from langchain_core.tools import tool

@tool
def web_search(query: str) -> str:
    """Search the web for information."""
    return f"Results for: {query}"
```

### Binding Tools

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o")
llm_with_tools = llm.bind_tools([web_search])
```

### Tool Node

```python
from langgraph.prebuilt import ToolNode

tools = [web_search]
tool_node = ToolNode(tools)

workflow.add_node("tools", tool_node)
```

## State Management

### State Definition

```python
from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]
    current_plan: str
    context: dict
```

### State Updates

```python
def node(state: AgentState) -> AgentState:
    return {
        "messages": [new_message],
        "current_plan": "Updated plan"
    }
```

## Error Handling

### Backend

```python
from fastapi import HTTPException

@app.exception_handler(Exception)
async def handle_exception(request, exc):
    return {
        "error": str(exc),
        "type": "agent_error"
    }
```

### Frontend

```typescript
import { CopilotKit } from "@copilotkit/react-core"

<CopilotKit
  runtimeUrl="..."
  onError={(error) => {
    console.error("AG-UI Error:", error)
  }}
>
  <App />
</CopilotKit>
```

## Best Practices

### 1. Event Streaming

- Emit events frequently for better UX
- Use `thinking` events for long operations
- Stream message chunks for responsiveness

### 2. State Management

- Keep state minimal
- Use TypedDict for type safety
- Document state shape

### 3. Tool Design

- Make tools focused and specific
- Provide clear descriptions
- Handle errors gracefully

### 4. Error Handling

- Catch and log all errors
- Provide user-friendly messages
- Include retry logic

### 5. Performance

- Use async/await
- Implement caching
- Set reasonable timeouts

## Advanced Features

### Context Enrichment

Provide real-time context to agents:

```typescript
import { useCopilotReadable } from "@copilotkit/react-core"

useCopilotReadable({
  description: "Current user data",
  value: userData,
})
```

### Generative UI

Render custom UI from agent responses:

```typescript
import { useCopilotAction } from "@copilotkit/react-core"

useCopilotAction({
  name: "renderChart",
  render: ({ status, result }) => {
    if (status === "complete") {
      return <Chart data={result} />
    }
  },
})
```

### Human-in-the-Loop

Request user input during execution:

```python
def node(state):
    if needs_confirmation:
        yield {"type": "confirmation_request", "message": "Proceed?"}
    # Wait for user response
```

## Resources

- **Documentation**: https://docs.ag-ui.com
- **GitHub**: https://github.com/ag-ui-protocol/ag-ui
- **Examples**: https://dojo.ag-ui.com
- **Discord**: AG-UI Community

## Troubleshooting

### Connection Issues

```typescript
// Check runtime URL
console.log(import.meta.env.VITE_API_URL)

// Verify CORS configuration
// Backend should allow origin
```

### Streaming Issues

```python
# Ensure proper response type
return StreamingResponse(
    generate_events(),
    media_type="text/event-stream"
)
```

### State Synchronization

```python
# Use JSON Patch for efficient updates
from jsonpatch import make_patch

patch = make_patch(old_state, new_state)
yield {"type": "state", "patch": patch}
```
