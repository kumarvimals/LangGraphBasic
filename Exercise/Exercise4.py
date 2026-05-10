from typing import TypedDict
from langgraph.graph import StateGraph,START,END
from IPython.display import Image,display

class AgentState(TypedDict):
    number1: int
    operation1: str
    number2: int 
    number3: int
    operation2: str
    number4: int
    finalNumber1: int 
    finalNumber2: int

def add_node1(state:AgentState) -> AgentState:
    """This is first add_node"""
    state['finalNumber1'] = state['number1'] + state['number2']
    return state

def subtract_node1(state:AgentState) -> AgentState:
    """This is first subtract_node"""
    state['finalNumber1'] = state['number1'] - state['number2']
    return state

def add_node2(state:AgentState) -> AgentState:
    """This is second add_node"""
    state['finalNumber2'] = state['number3'] + state['number4']
    return state

def subtract_node2(state:AgentState) -> AgentState:
    """This is second subtract_node"""
    state['finalNumber2'] = state['number3'] - state['number4']
    return state

def stage1_decide_next_node(state:AgentState)->AgentState:
    """This is first condition edge method"""
    if state['operation1'] =='+':
        return "addition_edge1"
    elif state['operation1'] =='-':
        return "subtraction_edge1"
    
def stage2_decide_next_node(state:AgentState)->AgentState:
    """This is first condition edge method"""
    if state['operation2'] =='+':
        return "addition_edge2"
    elif state['operation2'] =='-':
        return "subtraction_edge2"
        

graph = StateGraph(AgentState)        
graph.add_edge(START,"route")
graph.add_node("route",lambda state:state)
graph.add_conditional_edges(
    "route",
    stage1_decide_next_node,
    {
        "addition_edge1":"add_node1",
        "subtraction_edge1":"subtract_node1"
    }
)
graph.add_node("add_node1",add_node1)
graph.add_node("subtract_node1",subtract_node1)
graph.add_edge("add_node1","route2")
graph.add_edge("subtract_node1","route2")
graph.add_node("route2",lambda state:state)
graph.add_conditional_edges(
    "route2",
    stage2_decide_next_node,
    {
        "addition_edge2":"add_node2",
        "subtraction_edge2":"subtract_node2"
    }
)
graph.add_node("add_node2",add_node2)
graph.add_node("subtract_node2",subtract_node2)
graph.add_edge("add_node2",END)
graph.add_edge("subtract_node2",END)

app = graph.compile()


initial_state = AgentState(number1=10,operation1="-",number2=5,number3=7,number4=2,
                       operation2="+",finalNumber1=0,finalNumber2=0)

result = app.invoke(initial_state)

print(result)
