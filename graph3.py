from typing import TypedDict
from langgraph.graph import StateGraph, END
import math

class AgentState(TypedDict):
    name : str
    age: int
    skills: list[str]
    result: str

def first_node(state: AgentState) -> AgentState:

    state['result'] = f"Hi {state['name']}, Welcome to the system!"

    return state

def second_node(state: AgentState) -> AgentState:

    state['result'] = state['result'] + f" You are {state['age']} years old!"

    return state

def third_node(state: AgentState) -> AgentState:

    state['result'] = state['result'] + f" You have skills in: {', '.join(state['skills'])}."

    return state

graph = StateGraph(AgentState)

graph.add_node('first_node', first_node)
graph.add_node('second_node', second_node)
graph.add_node('third_node', third_node)

graph.set_entry_point('first_node')
graph.add_edge('first_node', 'second_node')
graph.add_edge('second_node', 'third_node')
graph.add_edge('third_node', END)

app = graph.compile()

import matplotlib.pyplot as plt
from PIL import Image
import io

img_data = app.get_graph().draw_mermaid_png()
img = Image.open(io.BytesIO(img_data))
plt.imshow(img)
plt.axis('off')
plt.show()

answer = app.invoke({'name': 'Jack', 'age': 27, 'skills': ['SQL', 'Python', 'Machine Learning']})
print(answer['result'])