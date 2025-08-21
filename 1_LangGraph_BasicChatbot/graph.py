from State import State
import os
from langchan.chat_models import init_chat_model
from dotenv import load_dotenv
from langgrpah.graph import StateGraph, START, END
load_dotenv()
from langchain_core.messages import HumanMessage

def generate_node(state:State)->State:
    description  =input(state.description)s