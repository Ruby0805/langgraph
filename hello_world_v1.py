#!/usr/bin/env python3
"""
Simple LangGraph Hello World Example
Demonstrates basic graph creation with nodes and edges
"""

from typing import TypedDict
from langgraph.graph import StateGraph, END


# Define the state schema
class State(TypedDict):
    message: str
    count: int


# Define node functions
def start_node(state: State) -> State:
    """Initial node that sets up the greeting"""
    print("📍 Starting the graph...")
    return {
        "message": "Hello",
        "count": state.get("count", 0) + 1
    }


def middle_node(state: State) -> State:
    """Middle node that adds to the message"""
    print("📍 Processing in middle node...")
    return {
        "message": f"{state['message']}, World",
        "count": state["count"] + 1
    }


def end_node(state: State) -> State:
    """Final node that completes the message"""
    print("📍 Finishing up...")
    return {
        "message": f"{state['message']}! 🌍",
        "count": state["count"] + 1
    }


def main():
    """Create and run the LangGraph"""

    # Create the graph
    workflow = StateGraph(State)

    # Add nodes
    workflow.add_node("start", start_node)
    workflow.add_node("middle", middle_node)
    workflow.add_node("end", end_node)

    # Add edges to define the flow
    workflow.set_entry_point("start")
    workflow.add_edge("start", "middle")
    workflow.add_edge("middle", "end")
    workflow.add_edge("end", END)

    # Compile the graph
    app = workflow.compile()

    # Run the graph
    print("\n" + "="*50)
    print("Running LangGraph Hello World")
    print("="*50 + "\n")

    initial_state = {"message": "", "count": 0}
    result = app.invoke(initial_state)

    print("\n" + "="*50)
    print("Final Result:")
    print("="*50)
    print(f"Message: {result['message']}")
    print(f"Nodes visited: {result['count']}")
    print()


if __name__ == "__main__":
    main()
