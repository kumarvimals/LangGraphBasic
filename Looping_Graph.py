from typing import TypedDict,List
from langgraph.graph import StateGraph,START,END
from IPython.display import Image,display
import random

class AgentState(TypedDict):
    name: str
    number: List[int]
    counter: int

def greeting_node(state:AgentState)->AgentState:
    """Greeting Node which says hi to the person"""
    state['name'] = f"Hi there, {state['name']}"
    state['counter'] = 0

    return state

def random_node(state:AgentState) ->AgentState:
    """ Generate the random nunber from 0 to 10"""
    state['number'].append(random.randint(0,10))
    state['counter'] += 1

    return state

def should_continue(state:AgentState) -> AgentState:
    """Function to decide what to do next"""
    if state['counter'] < 5:
        print("Entering loop",state['counter'])
        return "loop_edge"
    else:
        return "exit_edge"
    
graph = StateGraph(AgentState)
graph.set_entry_point("greeting_node")
graph.add_node("random_node",random_node)
graph.add_node("greeting_node",greeting_node)
graph.add_edge("greeting_node","random_node")
graph.add_conditional_edges(
    "random_node",
    should_continue,
    {
        "loop_edge":"random_node",
        "exit_edge":END
    }
)

app = graph.compile()

result = app.invoke({"name":"vimal","number":[],"counter":0})
print(result)
