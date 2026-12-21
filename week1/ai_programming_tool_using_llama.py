# Get Llama 3.2 to answer
OLLAMA_BASE_URL = "http://localhost:11434/v1"

ollama = OpenAI(base_url = OLLAMA_BASE_URL,api_key = 'alloha')

system_prompt = """
You are an expert programming tutor.
Answer technical and programming related questions in a structure and clear manner.
Also explain the code errors and steps to fix it.
Do not invent concepts and non existing information.
Respond in markdown.
Include code examples where appropriate.
Do not wrap the entire response in a code block.

"""

question = """
Please explain how this code works and why, also debug errors if any:
AttributeError: 'Choice' object has no attribute 'messages'
"""

def question_tool_llama(question):
    stream = ollama.chat.completions.create(
        model = MODEL_LLAMA,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question},
        ],
        stream=True
    )
    response = ""
    display_handle = display(Markdown(""), display_id=True)
    for chunk in stream:
        response += chunk.choices[0].delta.content or ''
        update_display(Markdown(response), display_id=display_handle.display_id)
    return response
question_tool_llama(question)
