from state import State
import os
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
load_dotenv()
from langchain_core.messages import HumanMessage
from langchain.prompts import PromptTemplate
from generate_node import generate_node
from reflector_node import reflection_node

# Define LLM
llm = init_chat_model("openai:gpt-4.1")

# Create graph
graph_builder = StateGraph(State)
generate ="Generate"
reflect ="Reflector"
# Add Nodes
graph_builder.add_node(generate,generate_node)
graph_builder.add_node(reflect,reflection_node)
graph_builder.set_entry_point(generate)

def should_continue(input: State):
    generation = input["generation"]
    if len(generation)>3:
        return END
    return reflect

# Add Edges
graph_builder.add_conditional_edges(generate, should_continue)
graph_builder.add_conditional_edges(reflect,lambda state:generate)


# Compile
graph = graph_builder.compile()

# Print Graph
graph.get_graph().draw_mermaid_png(output_file_path="graph.png")

if __name__=="__main__":
    desc ="""
        We are building a new feature for an e-commerce platform that allows users to create custom product bundles.
      A user should be able to select multiple products, combine them into a bundle, and apply bundle-specific discounts.
      Users can also save bundles for future purchases or share them with friends.

      Key goals: 
      - Improve user experience around bulk buying.
      - Increase revenue via bundled discounts.
      - Encourage sharing and reorders.
    """

    input= {"description":desc, "generation":[],"feedback":""
            }
    response= graph.invoke(input)
    print(response)