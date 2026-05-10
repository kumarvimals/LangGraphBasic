from typing import TypedDict,List
from langgraph.graph import StateGraph
from IPython.display import Image,display

class AgentState(TypedDict):
    name: str
    age: str
    final: str 

def first_node(state:AgentState) -> AgentState:
    """ This is the first node of our sequence"""
    state["final"] = f"Hi {state["name"]}! "

    return state

def second_node(state:AgentState) -> AgentState:
     """ This is the second node of our sequence"""
     state["final"] = state["final"] + f"You are {state['age']} years old!"

     return state


grap = StateGraph(AgentState)

grap.add_node("first_node",first_node)
grap.add_node("second_node",second_node)
grap.add_edge("first_node","second_node")
grap.set_entry_point("first_node")
grap.set_finish_point("second_node")

app = grap.compile()


result = app.invoke({"name":"vimal","age":42})

print(result["final"])
