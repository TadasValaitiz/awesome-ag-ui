"""FastAPI application with AG-UI protocol endpoints."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from ag_ui_langgraph import add_langgraph_fastapi_endpoint
from dotenv import load_dotenv
import os

from agents import create_chat_agent, create_research_agent, create_task_agent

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


# Create and add agent endpoints
chat_agent = create_chat_agent()
research_agent = create_research_agent()
task_agent = create_task_agent()

# Add AG-UI endpoints for each agent
add_langgraph_fastapi_endpoint(app, chat_agent, "/agent/chat")
add_langgraph_fastapi_endpoint(app, research_agent, "/agent/research")
add_langgraph_fastapi_endpoint(app, task_agent, "/agent/task")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
