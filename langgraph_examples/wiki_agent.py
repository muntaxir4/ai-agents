from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from llm import llm
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
import wikipedia
from langgraph.prebuilt import ToolNode, tools_condition


# Define the State
class State(TypedDict):

    # Define messages with metadata
    messages: Annotated[list, add_messages]


# Initialize StateGraph
graph_builder = StateGraph(State)

# Initialize Wikipedia API wrapper to fetch top one result
api_wrapper = WikipediaAPIWrapper(top_k_results=10, wiki_client=wikipedia)

# Create a Wikipedia query tool using the API wrapper
wikipedia_tool = WikipediaQueryRun(api_wrapper=api_wrapper)
tools = [wikipedia_tool]


# Modify chatbot function to respond with Wikipedia
def chatbot(state: State):
    # Bind the Wikipedia tool to the language model
    llm_with_tools = llm.bind_tools(tools)
    return {"messages": [llm_with_tools.invoke(state["messages"])]}


# Add chatbot node to the graph
graph_builder.add_node("chatbot", chatbot)

# Create a ToolNode to handle tool calls and add it to the graph
tool_node = ToolNode(tools=[wikipedia_tool])
graph_builder.add_node("tools", tool_node)

# Set up a condition to direct from chatbot to tool or END node
graph_builder.add_conditional_edges("chatbot", tools_condition)

# Connect tools back to chatbot and connect START and END nodes
graph_builder.add_edge("tools", "chatbot")
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

graph = graph_builder.compile()


def non_stream_graph(user_input: str):
    initial_state: State = {"messages": [("user", user_input)]}
    response = graph.invoke(initial_state)
    print(response["messages"][-1].content, "\n\n")


user_query = "What is the latest OpenAI model based on wiki?"
non_stream_graph(user_query)
