from state import State
import os
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
load_dotenv()
from langchain_core.messages import HumanMessage
from langchain.prompts import PromptTemplate
from generate_node import generate_node
from langchain_openai import ChatOpenAI


# Create Nodes
def reflection_node(input:State)->State:
    description = input["description"]
    story = input["generation"]

    text = """
    You are a Technical Product Manager skilled at evaluating user stories using the INVEST principle 
    (Independent, Negotiable, Valuable, Estimable, Small, Testable).

    Given previously generated user stories and their acceptance criteria, 
    critique them based on the INVEST principle and provide specific, actionable feedback for improvement.

    For each user story:
    1. Identify any INVEST criteria that are not fully met.
    2. Explain why the criteria are not met.
    3. Suggest clear improvements to make the user story adhere to the INVEST standard.
    Product description: {description}
    Previous stories (optional):{story}
  
    """

    prompt = PromptTemplate(
        input_variables = ["description","story"],
        template = text
    )
    llm = ChatOpenAI(model = "gpt-4")
    chain = prompt | llm
    result = chain.invoke (
        {
        "description" :description,
        "story" :story
        
        }
    )
    response = result.content
    return {
        **input,
        "feedback": response
    }