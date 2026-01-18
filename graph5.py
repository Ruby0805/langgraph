from typing import TypedDict
from langgraph.graph import StateGraph, START, END
import math

class AgentState(TypedDict):
    name: str
    number: list[int]
    counter: int

def greeting_node(state:AgentState) -> AgentState:
    '''Greeting node say hi to the person'''
    state['name'] = f'Hi {state['name']}, welcome!'
    state['counter'] = 0

def random_node(state:AgentState) -> AgentState:
    '''Generate a random number from 0 to 10'''
    state['number'].append(random.randint(0, 10))
    state['counter'] += 1

def should_continue(state: AgentState) -> AgentState:
    if state['counter'] < 5:
        print('ENTERING LOOP', state['counter'])
        return 'loop'
    else:
        return 'exit'

graph = StateGraph(AgentState)

graph.add_node('greeting', greeting_node)
graph.add_node('random_node', random_node)


graph.add_edge(START, 'greeting')
graph.add_edge('greeting', 'random_node')
graph.add_conditional_edges(
    'random_node',
    should_continue,
    {
        'loop': 'random_node',
        'exit': END
    }
)

app = graph.compile()

import matplotlib.pyplot as plt
from PIL import Image
import io

img_data = app.get_graph().draw_mermaid_png()
img = Image.open(io.BytesIO(img_data))
plt.imshow(img)
plt.axis('off')
plt.show()

answer = app.invoke({'name': 'Andy', 'number': [], 'counter': -1})
print(answer['result'])

