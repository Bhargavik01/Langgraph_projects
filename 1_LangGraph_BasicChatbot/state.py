from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages


class State(TypedDict):
    description: str,
    generation: Annotated[list,],
    feedback:str


graph_builder = StateGraph(State)