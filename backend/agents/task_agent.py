"""Task planning and execution agent."""

from typing import TypedDict, Annotated, Sequence, List
from langchain_core.messages import BaseMessage, SystemMessage, HumanMessage, AIMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
import os
import json


@tool
def create_task_plan(goal: str) -> str:
    """Create a detailed task plan to achieve a goal.

    Args:
        goal: The goal to achieve

    Returns:
        A structured task plan
    """
    # Mock task planning logic
    tasks = [
        {"id": 1, "title": "Research", "description": f"Research how to achieve: {goal}"},
        {"id": 2, "title": "Plan", "description": "Create detailed plan"},
        {"id": 3, "title": "Execute", "description": "Execute the plan"},
        {"id": 4, "title": "Review", "description": "Review and refine"}
    ]
    return json.dumps(tasks, indent=2)


@tool
def execute_task(task_id: int, task_description: str) -> str:
    """Execute a specific task.

    Args:
        task_id: The task ID
        task_description: Description of the task

    Returns:
        Task execution result
    """
    return f"Executed task {task_id}: {task_description} - Status: Completed"


@tool
def get_task_status(task_id: int) -> str:
    """Get the status of a task.

    Args:
        task_id: The task ID

    Returns:
        Task status
    """
    statuses = ["pending", "in_progress", "completed", "blocked"]
    return f"Task {task_id} status: completed"


class TaskState(TypedDict):
    """State for the task agent."""
    messages: Annotated[Sequence[BaseMessage], add_messages]
    current_plan: str


def planner_node(state: TaskState) -> TaskState:
    """Plan tasks based on user input."""
    llm = ChatOpenAI(
        model="gpt-4o",
        temperature=0,
        api_key=os.getenv("OPENAI_API_KEY")
    )

    llm_with_tools = llm.bind_tools([create_task_plan, execute_task, get_task_status])

    system_message = SystemMessage(
        content="""You are a task planning assistant. Your role is to:
1. Break down complex goals into manageable tasks
2. Create detailed execution plans
3. Track task progress
4. Provide status updates

Use the available tools to create plans, execute tasks, and check status."""
    )

    messages = [system_message] + list(state["messages"])
    response = llm_with_tools.invoke(messages)

    return {"messages": [response]}


def should_continue(state: TaskState) -> str:
    """Determine if we should continue to tools or end."""
    last_message = state["messages"][-1]

    if not hasattr(last_message, "tool_calls") or not last_message.tool_calls:
        return "end"
    return "continue"


def create_task_agent():
    """Create a task planning and execution agent.

    This agent breaks down complex goals into tasks,
    creates execution plans, and tracks progress.
    """
    workflow = StateGraph(TaskState)

    # Create tool node
    tools = [create_task_plan, execute_task, get_task_status]
    tool_node = ToolNode(tools)

    # Add nodes
    workflow.add_node("planner", planner_node)
    workflow.add_node("tools", tool_node)

    # Set entry point
    workflow.set_entry_point("planner")

    # Add conditional edges
    workflow.add_conditional_edges(
        "planner",
        should_continue,
        {
            "continue": "tools",
            "end": END
        }
    )

    # After tools, go back to planner
    workflow.add_edge("tools", "planner")

    return workflow.compile()
