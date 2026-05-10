from typing import TypedDict,List
from langgraph.graph import StateGraph
from IPython.display import Image,display 

class AgentState(TypedDict):
    name: str
    age: str
    skills: List[str]
    result: str

def first_node(state:AgentState) -> AgentState:
    """This is first node prints welcome message"""
    state['result'] = f"{state['name']}, welcome to the system! "
    return state

def second_node(state:AgentState) ->AgentState:
    """This is second node prints Age detail"""
    state['result'] = state['result']+f"You are {state['age']} years old! "
    return state

def third_node(state:AgentState) ->AgentState:
    """This is Third node prints skills detail"""
    state['result'] = state['result']+f"You have skills in {','.join(state['skills'])} "
    return state 

graph = StateGraph(AgentState)

graph.add_node("first_node",first_node)
graph.add_node("second_nore",second_node)
graph.add_node("third_node",third_node)
graph.set_entry_point("first_node")
graph.set_finish_point("third_node")
graph.add_edge("first_node","second_nore")
graph.add_edge("second_nore","third_node")

app = graph.compile()

output = app.invoke({"name":"vimal","age":42,"skills":["java","python","sql"]})

print(output["result"])