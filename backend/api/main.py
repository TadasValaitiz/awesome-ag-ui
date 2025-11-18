"""FastAPI application with AG-UI protocol endpoints."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from dotenv import load_dotenv
import json
import os

from agents import create_chat_agent, create_research_agent, create_task_agent
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI(
    title="AG-UI LangGraph Backend",
    description="LangGraph agents with AG-UI protocol",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Vite and typical React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: List[Message]


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "name": "AG-UI LangGraph Backend",
        "version": "1.0.0",
        "agents": [
            {
                "name": "Chat Agent",
                "endpoint": "/agent/chat",
                "description": "Simple conversational agent for Q&A and discussion"
            },
            {
                "name": "Research Agent",
                "endpoint": "/agent/research",
                "description": "Research agent with web search and analysis capabilities"
            },
            {
                "name": "Task Agent",
                "endpoint": "/agent/task",
                "description": "Task planning and execution agent"
            }
        ],
        "docs": "/docs"
    }


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy"}


async def stream_agent_response(agent, messages: List[Message]):
    """Stream agent responses in SSE format."""
    # Convert messages to LangChain format
    lc_messages = []
    for msg in messages:
        if msg.role == "user":
            lc_messages.append(HumanMessage(content=msg.content))
        elif msg.role == "assistant":
            lc_messages.append(AIMessage(content=msg.content))
        elif msg.role == "system":
            lc_messages.append(SystemMessage(content=msg.content))

    # Stream events from the agent
    try:
        async for event in agent.astream_events(
            {"messages": lc_messages},
            version="v2"
        ):
            event_type = event.get("event")

            # Stream assistant messages
            if event_type == "on_chat_model_stream":
                chunk = event.get("data", {}).get("chunk")
                if chunk and hasattr(chunk, "content") and chunk.content:
                    yield f"data: {json.dumps({'type': 'content', 'content': chunk.content})}\n\n"

            # Stream tool calls
            elif event_type == "on_tool_start":
                tool_name = event.get("name", "unknown")
                tool_input = event.get("data", {}).get("input", {})
                yield f"data: {json.dumps({'type': 'tool_start', 'tool': tool_name, 'input': tool_input})}\n\n"

            # Stream tool results
            elif event_type == "on_tool_end":
                tool_name = event.get("name", "unknown")
                tool_output = event.get("data", {}).get("output", "")
                yield f"data: {json.dumps({'type': 'tool_end', 'tool': tool_name, 'output': str(tool_output)})}\n\n"

    except Exception as e:
        yield f"data: {json.dumps({'type': 'error', 'error': str(e)})}\n\n"

    yield "data: [DONE]\n\n"


# Create agent instances
chat_agent = create_chat_agent()
research_agent = create_research_agent()
task_agent = create_task_agent()


@app.post("/agent/chat")
async def chat_endpoint(request: ChatRequest):
    """Chat agent endpoint with streaming."""
    return StreamingResponse(
        stream_agent_response(chat_agent, request.messages),
        media_type="text/event-stream"
    )


@app.post("/agent/research")
async def research_endpoint(request: ChatRequest):
    """Research agent endpoint with streaming."""
    return StreamingResponse(
        stream_agent_response(research_agent, request.messages),
        media_type="text/event-stream"
    )


@app.post("/agent/task")
async def task_endpoint(request: ChatRequest):
    """Task agent endpoint with streaming."""
    return StreamingResponse(
        stream_agent_response(task_agent, request.messages),
        media_type="text/event-stream"
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
