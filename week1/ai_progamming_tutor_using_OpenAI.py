# imports
import os 
import json
from dotenv import load_dotenv
from IPython.display import Markdown, display, update_display
from openai import OpenAI
# constants

MODEL_GPT = 'gpt-4o-mini'
MODEL_LLAMA = 'llama3.2'

# set up environment
load_dotenv(override=True)
api_key = os.getenv('OPENAI_API_KEY')

openai = OpenAI()

# Check the key

if not api_key:
    print("No API key was found")
else:
    print("API key found and looks good so far!")

#question = """
#Please explain what this code does and why:
#yield from {book.get("author") for book in books if book.get("author")}
#"""

question = """
Please explain how this code works and why:
for chunk in stream:
        response += chunk.choices[0].delta.content or ''
        update_display(Markdown(response), display_id=display_handle.display_id)
"""
system_prompt = """
You are an expert programming tutor.
Answer technical and programming related questions in a structure and clear manner.
Also explain the code errors and steps to fix it.
Do not invent concepts and non existing information.
Respond in markdown.
Include code examples where appropriate.
Do not wrap the entire response in a code block.

"""
# Get gpt-4o-mini to answer, with streaming
def question_tool_GPT(question):
    stream = openai.chat.completions.create(
        model = MODEL_GPT,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ],
        stream=True
    )
    response = ""
    display_handle = display(Markdown(""), display_id=True)
    for chunk in stream:
        response += chunk.choices[0].delta.content or ''
        update_display(Markdown(response), display_id=display_handle.display_id)

question_tool_GPT(question)
    
