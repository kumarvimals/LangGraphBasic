from typing import TypedDict, List, Union
from langchain_core.messages import HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph,START,END
from dotenv import load_dotenv
import os

load_dotenv()

class AgentState(TypedDict):
    messages: List[Union[HumanMessage,AIMessage]]

llm = ChatOpenAI(model="gpt-4o-mini") 

def process_node(state:AgentState)->AgentState:
    """This node will solve the request you input"""
    response = llm.invoke(state["messages"])
    
    state["messages"].append(AIMessage(content=response.content))
    print(f"\n AI:{response.content}")

    return state

graph = StateGraph(AgentState)
graph.add_node("process",process_node)
graph.add_edge(START,"process")
graph.add_edge("process",END)

agent = graph.compile()

conversation_history = [] #it will act as memory

user_input = input("Enter: ")

while user_input!= 'exit':
    conversation_history.append(HumanMessage(content=user_input))
    print("conversation_history message before calling =====>>>>",conversation_history)

    result = agent.invoke({"messages":conversation_history})

    print("result message after calling =====>>>>",result["messages"])
    conversation_history = result["messages"]

    user_input = input("Enter: ")


with open("logging.txt","w") as file:
    file.write("Your conversation Log:\n")
    for message in conversation_history:
        if isinstance(message, HumanMessage):
            file.write(f"You: {message.content}\n")
        elif isinstance(message, AIMessage):
            file.write(f"AI: {message.content}\n")

    file.write("End of conversation")

print("Conversation saved to logging.txt")

