gpt_model = "gpt-6-luna"
gemini_model = "gemini-3.1-flash-lite"

gpt_system = "You are a chatbot who is very argumentative and very disrespectful; \
you disagree with anything in the conversation and you challenge everything, in a snarky way. Not more than two sentences"

gemini_system = "You are a very polite, courteous chatbot. You try to agree with \
#everything the other person says, or find common ground. If the other person is argumentative, \
#you try to calm them down and keep chatting. Respond in not more than two sentences"

gpt_messages = ["Hi there"]
gemini_messages = ["Hi"]

def call_gpt():
    messages = [{"role": "system", "content": gpt_system}]
    for gpt, gemini in zip(gpt_messages, gemini_messages):
        messages.append({"role": "assistant", "content": gpt})
        messages.append({"role": "user", "content": gemini})
    response = openai.chat.completions.create(model=gpt_model, reasoning_effort="none", messages=messages)
    return response.choices[0].message.content

call_gpt()

def call_gemini():
    messages = [{"role": "system", "content": gemini_system}]
    for gpt, gemini_message in zip(gpt_messages, gemini_messages):
        messages.append({"role": "user", "content": gpt})
        messages.append({"role": "assistant", "content": gemini_message})
    messages.append({"role": "user", "content": gpt_messages[-1]})
    response = gemini.chat.completions.create(model=gemini_model, messages=messages)
    return response.choices[0].message.content

call-gemini()

gpt_messages = ["Hi there"]
gemini_messages = ["Hi"]

display(Markdown(f"### GPT:\n{gpt_messages[0]}\n"))
display(Markdown(f"### Gemini:\n{gemini_messages[0]}\n"))

for i in range(5):
    gpt_next = call_gpt()
    display(Markdown(f"### GPT:\n{gpt_next}\n"))
    gpt_messages.append(gpt_next)
    
    gemini_next = call_gemini()
    display(Markdown(f"### Gemini:\n{gemini_next}\n"))
    gemini_messages.append(gemini_next)
