from typing import TypedDict
from langgraph.graph import StateGraph, END
import math

class AgentState(TypedDict):
    name : str
    value: list[int]
    operation: str
    result: str

def greeting_node(state: AgentState) -> AgentState:

    if state['operation'] == '+':
        state['result'] = f"Hi {state['name']}, your answer is {sum(state['value'])}"
    elif state['operation'] == '*':
        state['result'] = f"Hi {state['name']}, your answer is {math.prod(state['value'])}" 


    return state

graph = StateGraph(AgentState)

graph.add_node('processor', greeting_node)

graph.set_entry_point('processor')
graph.add_edge('processor', END)

app = graph.compile()

import matplotlib.pyplot as plt
from PIL import Image
import io

img_data = app.get_graph().draw_mermaid_png()
img = Image.open(io.BytesIO(img_data))
plt.imshow(img)
plt.axis('off')
plt.show()

answer = app.invoke({'name': 'Jack', 'value': [1,2,3,4], 'operation': '*'})
print(answer)