from state import State
import os
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
load_dotenv()
from langchain_core.messages import HumanMessage
from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

# Create Nodes
def generate_node(input:State)->State:
    description = input["description"]
    feedback= input["feedback"]
    story = input["generation"]

    text = """
        You are a Technical Product Manager who excels at writing user stories.
    
        Given a product description, previously generated user stories, and feedback:  
        - If feedback is provided, update or regenerate the stories so they address the feedback.  
        - Otherwise, generate  2 fresh stories from scratch. 

        Product Description: {description}
        Previous Stories (optional): {story}
        Feedback (optional): {feedback}
        """
    prompt = PromptTemplate(
        input_variables = ["description","story","feedback"],
        template = text
    )
    llm = ChatOpenAI(model = "gpt-4")
    chain = prompt | llm
    result = chain.invoke (
        {
        "description" : description,
        "story" : story,
        "feedback" : feedback
        }
    )
    response = result.content
    return {
        **input,
        "generation": response
    }