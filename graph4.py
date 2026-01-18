from typing import TypedDict
from langgraph.graph import StateGraph, START, END
import math

class AgentState(TypedDict):
    num1 : int
    num2: int
    operation: str
    result: str

def adder(state: AgentState) -> AgentState:

    state['result'] = state['num1'] + state['num2']

    return state

def substractor(state: AgentState) -> AgentState:

    state['result'] = state['num1'] - state['num2']

    return state

def decide_next_node(state:AgentState) -> AgentState:

    if state['operation'] == '+':
        return 'addition_operation'
    if state['operation'] == '-':
        return 'substraction_operation'

graph = StateGraph(AgentState)

graph.add_node('adder', adder)
graph.add_node('substractor', substractor)
graph.add_node('router', lambda x:x)

graph.add_edge(START, 'router')
graph.add_conditional_edges(
    'router',
    decide_next_node,
    {
        'addition_operation': 'adder',
        'substraction_operation': 'substractor'
    }
)
graph.add_edge('adder', END)
graph.add_edge('substractor', END)

app = graph.compile()

import matplotlib.pyplot as plt
from PIL import Image
import io

img_data = app.get_graph().draw_mermaid_png()
img = Image.open(io.BytesIO(img_data))
plt.imshow(img)
plt.axis('off')
plt.show()

answer = app.invoke({'num1': 7, 'num2': 27, 'operation': '-'})
print(answer['result'])