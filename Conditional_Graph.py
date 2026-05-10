from typing import TypedDict,List
from langgraph.graph import StateGraph,START,END
from IPython.display import Image,display

class AgentState(TypedDict):
    number1: int
    operation: str
    number2: int
    finalNumber: int 

def adder(state:AgentState) -> AgentState:
    """This node adds the 2 number"""
    state['finalNumber'] = state['number1']+state['number2']
    return state

def subtractor(state:AgentState) -> AgentState:
    """This node subtract the 2 number"""
    state['finalNumber'] = state['number1'] - state['number2']
    return state

def decide_next_node(state:AgentState)->AgentState:
    if state['operation'] =='+':
        return "addition_edge"
    elif state['operation'] =='-':
        return "subtraction_edge"
    

graph = StateGraph(AgentState)
graph.add_node("add_node",adder)
graph.add_node("subtract_node",subtractor)
graph.add_node("route",lambda state:state)

graph.add_edge(START,"route")
graph.add_conditional_edges(
    "route",
    decide_next_node,
    {
        "addition_edge":"add_node",
        "subtraction_edge":"subtract_node"
    }
)
graph.add_edge("add_node",END)
graph.add_edge("subtract_node",END)

app = graph.compile()

agentStateDict = AgentState(number1 = 10, operation = "-", number2 = 5)

result = app.invoke(agentStateDict)

print(result)