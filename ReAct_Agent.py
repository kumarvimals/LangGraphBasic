from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage # Foundational class for all message type in langGraph
from langchain_core.messages import ToolMessage # Passes data back to LLM after it calls a tool such as the content
from langchain_core.messages import SystemMessage # Message providing instruction to LLM
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph,START,END
from langgraph.prebuilt import ToolNode
from dotenv import load_dotenv
import os

load_dotenv()

#Annotated - provides additional context without affecting the type itself
#Sequence - To automatically handle the state updates for sequences such 
            # as by adding new messages to chat history

# add_messages - is Reducer Function 
    # Reducer Function - Rule that controls how updates from nodes are combined with existing state.
    #Tells us how to merge new data into the current state
    # Without a reducer, updates would have replaces the existing value entirely!

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]

@tool
def add(a: int, b:int):
    """This is an addition function that adds 2 numbers together"""
    return a + b

@tool
def subtract(a: int, b:int):
    """subtraction function """
    return a + b

@tool
def multiply(a: int, b:int):
    """multiply function """
    return a + b

tools_lst =[add,subtract,multiply]

model = ChatOpenAI(model="gpt-4o").bind_tools(tools_lst)

def model_call(state:AgentState) -> AgentState:
    system_prompt = SystemMessage(content=
                                  "You are my AI assistant, Please answer my query to the best of your ability")
    response = model.invoke([system_prompt]+ state["messages"])
    return {"messages":[response]}
    
def should_continue(state:AgentState)->AgentState:
    messages = state["messages"]
    last_message = messages[-1]
    if not last_message.tool_calls:
        return "end"
    else:
        return "continue"
    
graph = StateGraph(AgentState)
graph.add_node("our_agent",model_call)

#tool node
tool_node = ToolNode(tools=tools_lst)
graph.add_node("tools",tool_node)

graph.set_entry_point("our_agent")

graph.add_conditional_edges(
    "our_agent",
    should_continue,
    {
        "continue":"tools",
        "end":END
    }
)

graph.add_edge("tools","our_agent")

app = graph.compile()

def print_stream(stream):
    for s in stream:
        messageout = s["messages"][-1]

        if isinstance(messageout, tuple):
            print(messageout)
        else:
            messageout.pretty_print()
            

inputs = {"messages":[("user", "Add 34 + 21.")]}

response = app.stream(inputs,stream_mode="values")

print_stream(response)