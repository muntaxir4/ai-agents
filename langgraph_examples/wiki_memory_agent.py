from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from llm import llm
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
import wikipedia
from langgraph.prebuilt import ToolNode, tools_condition

# Import the modules for saving memory
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.runnables.config import RunnableConfig


# Define the State
class State(TypedDict):

    # Define messages with metadata
    messages: Annotated[list, add_messages]


# Modify the graph with memory checkpointing
memory = MemorySaver()

# Initialize StateGraph
graph_builder = StateGraph(State)

# Initialize Wikipedia API wrapper to fetch top one result
api_wrapper = WikipediaAPIWrapper(top_k_results=3, wiki_client=wikipedia)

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

graph = graph_builder.compile(checkpointer=memory)


config: RunnableConfig = {"configurable": {"thread_id": "single_session_memory"}}


# Set up a streaming function for a single user
def stream_memory_responses(user_input: str):

    # Stream the events in the graph
    for event in graph.stream({"messages": [("user", user_input)]}, config):

        # Return the agent's last response
        for value in event.values():
            if "messages" in value and value["messages"]:
                print("Agent:", value["messages"][-1].content, "\n")


stream_memory_responses("Tell me about Football.")
stream_memory_responses("When and who developed it?")

# print("\nNow let's see the saved memory checkpoint:\n")
# print(memory.get(config))
