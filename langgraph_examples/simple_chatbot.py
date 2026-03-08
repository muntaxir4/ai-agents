from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from llm import llm


# Define the State
class State(TypedDict):

    # Define messages with metadata
    messages: Annotated[list, add_messages]


# Initialize StateGraph
graph_builder = StateGraph(State)


# Define chatbot function to respond with the model
def chatbot(state: State):
    return {"messages": [llm.invoke(state["messages"])]}


# Add chatbot node to the graph
graph_builder.add_node("chatbot", chatbot)

# Define the start and end of the conversation flow
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

# Compile the graph to prepare for execution
graph = graph_builder.compile()

# Example of executing the graph with an initial message


def non_stream_graph(user_input: str):
    initial_state: State = {"messages": [("user", user_input)]}
    response = graph.invoke(initial_state)
    print(response["messages"][-1].content, "\n\n")


# Define a function to execute the chatbot based on user input
def stream_graph(user_input: str):
    # Start streaming events from the graph with the user's input
    for event in graph.stream({"messages": [("user", user_input)]}):

        # Retrieve and print the chatbot node responses
        for value in event.values():
            print("Agent:", value["messages"][-1].content, "\n")


# Define the user query and run the chatbot
user_query = "Hey, what's up, which model is this?"
non_stream_graph(user_query)
stream_graph(user_query)
