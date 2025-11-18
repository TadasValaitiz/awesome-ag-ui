"""Research agent with web search and analysis capabilities."""

from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage, SystemMessage, HumanMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
import os


@tool
def web_search(query: str) -> str:
    """Search the web for information.

    Args:
        query: The search query

    Returns:
        Search results
    """
    # This is a mock implementation. In production, integrate with a real search API
    return f"Search results for '{query}': [Mock data - integrate with real search API like Tavily or SerpAPI]"


@tool
def analyze_data(data: str) -> str:
    """Analyze data and provide insights.

    Args:
        data: The data to analyze

    Returns:
        Analysis results
    """
    return f"Analysis of data: The data contains {len(data)} characters. [Mock analysis - add real analysis logic]"


class ResearchState(TypedDict):
    """State for the research agent."""
    messages: Annotated[Sequence[BaseMessage], add_messages]


def research_node(state: ResearchState) -> ResearchState:
    """Process research tasks."""
    llm = ChatOpenAI(
        model="gpt-4o",
        temperature=0,
        api_key=os.getenv("OPENAI_API_KEY")
    )

    # Bind tools to the LLM
    llm_with_tools = llm.bind_tools([web_search, analyze_data])

    # Add system message for research guidance
    messages = [
        SystemMessage(content="You are a research assistant. Use the available tools to search for information and analyze data. Be thorough and cite your sources.")
    ] + list(state["messages"])

    response = llm_with_tools.invoke(messages)
    return {"messages": [response]}


def should_continue(state: ResearchState) -> str:
    """Determine if we should continue to tools or end."""
    last_message = state["messages"][-1]

    # If there are no tool calls, we're done
    if not hasattr(last_message, "tool_calls") or not last_message.tool_calls:
        return "end"
    return "continue"


def create_research_agent():
    """Create a research agent with tool capabilities.

    This agent can search the web and analyze data,
    useful for in-depth research tasks.
    """
    workflow = StateGraph(ResearchState)

    # Create tool node
    tools = [web_search, analyze_data]
    tool_node = ToolNode(tools)

    # Add nodes
    workflow.add_node("research", research_node)
    workflow.add_node("tools", tool_node)

    # Set entry point
    workflow.set_entry_point("research")

    # Add conditional edges
    workflow.add_conditional_edges(
        "research",
        should_continue,
        {
            "continue": "tools",
            "end": END
        }
    )

    # After tools, go back to research
    workflow.add_edge("tools", "research")

    return workflow.compile()
