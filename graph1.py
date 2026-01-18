from typing import TypedDict
from langgraph.graph import StateGraph, END

class AgentState(TypedDict):
    message : str

def greeting_node(state: AgentState) -> AgentState:

    state['message'] = state['message'] + ", you did a good job!"

    return state

graph = StateGraph(AgentState)

graph.add_node('greeter', greeting_node)

graph.set_entry_point('greeter')
graph.add_edge('greeter', END)

app = graph.compile()

import matplotlib.pyplot as plt
from PIL import Image
import io

img_data = app.get_graph().draw_mermaid_png()
img = Image.open(io.BytesIO(img_data))
plt.imshow(img)
plt.axis('off')
plt.show()

answer = app.invoke({'message': Bob})