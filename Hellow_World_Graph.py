from typing import Dict,TypedDict
from langgraph.graph import StateGraph # framework that helps you design and manage the flow of task in your application using graph
from IPython.display import Image, display

# we create AgentState - Shared data structure that keeps track of information as your 
# application runs

class AgentState(TypedDict): # our state schema
    message : str


def greeting_node(state:AgentState) -> AgentState:
    """Simple node that adds a greeting message to the state"""
    state['message'] = "Hey "+ state['message'] + ", how is your day going"
    return state

graph = StateGraph(AgentState)

graph.add_node("greeter",greeting_node)

graph.set_entry_point("greeter")
graph.set_finish_point("greeter")

app = graph.compile()

display(Image(app.get_graph().draw_mermaid_png()))

result = app.invoke({"message":"Vimal"})

print(result["message"])