from typing import TypedDict
from langgraph.graph import StateGraph, END
from app.tools.registry import MCPToolRegistry


registry = MCPToolRegistry()


class GraphState(TypedDict):
    content: str
    task: str
    result: str


def process_node(state: GraphState) -> GraphState:
    task_map = {
        "read": "read",
        "analyze": "analyze",
        "summarize": "summarize",
        "write_docs": "write_docs",
    }

    tool_name = task_map.get(state["task"], "summarize")
    tool = registry.get(tool_name)
    state["result"] = tool.run(state["content"])
    return state


def build_graph():
    workflow = StateGraph(GraphState)
    workflow.add_node("process", process_node)
    workflow.set_entry_point("process")
    workflow.add_edge("process", END)
    return workflow.compile()
