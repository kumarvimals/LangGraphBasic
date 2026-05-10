from typing import TypedDict,List
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    values: List[int]
    name: str
    result: str

def process_node(state:AgentState) -> AgentState:
    """This function handles multiple inputs"""
    state['result'] = f"Hi {state['name'] } ! Your sum {sum(state['values'])}"
    return state

graph = StateGraph(AgentState)
graph.add_node("process",process_node)
graph.set_entry_point("process")
graph.set_finish_point("process")

app = graph.compile()

finalresult = app.invoke({"name":"Vimal","values":[1,2,3,4,5]})

print(finalresult)
print(finalresult["result"])