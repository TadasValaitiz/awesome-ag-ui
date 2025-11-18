"""Simple chat agent with conversational capabilities."""

from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
import os


class ChatState(TypedDict):
    """State for the chat agent."""
    messages: Annotated[Sequence[BaseMessage], add_messages]


def chat_node(state: ChatState) -> ChatState:
    """Process chat messages."""
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7,
        api_key=os.getenv("OPENAI_API_KEY")
    )

    response = llm.invoke(state["messages"])
    return {"messages": [response]}


def create_chat_agent():
    """Create a simple chat agent.

    This agent provides basic conversational capabilities,
    perfect for general Q&A and discussion.
    """
    workflow = StateGraph(ChatState)

    # Add nodes
    workflow.add_node("chat", chat_node)

    # Set entry point
    workflow.set_entry_point("chat")

    # Add edge to end
    workflow.add_edge("chat", END)

    return workflow.compile()
