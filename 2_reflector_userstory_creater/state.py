from typing import TypedDict,Annotated
from langgraph.graph.message import add_messages
from langchain_core.messages import AnyMessage
class State(TypedDict):
    description: str
    generation: Annotated[list[AnyMessage],add_messages]
    feedback : str
