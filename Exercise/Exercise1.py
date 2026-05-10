from typing import Dict,TypedDict
from langgraph.graph import StateGraph
from IPython.display import Image, display

class AgentState(TypedDict):
    name : str

def compliment_node(state:AgentState)->AgentState:
    """Simple node that adds a compliment message to the state"""
    state["name"] = state["name"]+" you're doing an amazing job learning LangGraph!"
    return state

grap = StateGraph(AgentState)

grap.add_node("compliment",compliment_node)
grap.set_entry_point("compliment")
grap.set_finish_point("compliment")

app = grap.compile()

result = app.invoke({"name":"Vimal"})

print(result["name"])