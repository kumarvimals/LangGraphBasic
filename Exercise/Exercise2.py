from typing import TypedDict,List
from langgraph.graph import StateGraph
from IPython.display import Image,display
from functools import reduce
import operator

class AgentState(TypedDict):
    name: str
    values: List[int]
    operation: str 
    result: str 

def calculate_node(state:AgentState) -> AgentState:
    """This function handles multiple inputs or sum the inputs"""
    if state["operation"] =="+":
        state["result"] = f"Hi {state["name"]}, your answer is:{sum(state["values"])} "
    elif state["operation"] =="*":
        state["result"] = f"Hi {state["name"]}, your answer is:{reduce(operator.mul,state["values"],1)} "
    else:
        state["result"] = "Invalid Operation Symbol"

    return state    

            
grap = StateGraph(AgentState)            

grap.add_node("calculate",calculate_node)
grap.set_finish_point("calculate")
grap.set_entry_point("calculate")

app = grap.compile()

output = app.invoke({"name":"Vimal","values":[1,2,3,4],"operation":"-"})

print(output["result"])

