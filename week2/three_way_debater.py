#three-way-debate between gpt,ollama and gemini

gpt_model = "gpt-6-luna"
ollama_model = "llama3.2"
gemini_model = "gemini-3.1-flash-lite"

gpt_system = """
You are a master debater who believes Ronaldo is better
than Messi. Defend Ronaldo using achievements, statistics
and personality. Do not invent statistics.
"""

ollama_system = """
You are a casual football fan who does not know much
about football. You are easily persuaded by convincing 
arguments and entertaining opinions.
"""

gemini_system = """
You are a die-hard Messi supporter who passionately
challenges anyone who believes Ronaldo is better.
Do not invent statistics.
"""

conversation = [
    "GPT = Ronaldo is the greatest footballer of all time",
    "Gemini = No, i think messi wins purely due to his extraordinary skill and talent",
    "Ollama = I think whoever has the most fans is the true winner."
]


user_prompt = """
You are {name}, participating in a football debate.

The conversation so far is as follows:

{conversation}

Respond to the other participants and give your
next argument. Keep your response under 100 words.
"""


def call_gpt():
    messages = [
        {"role": "system", "content": gpt_system},
        {
            "role": "user",
            "content": user_prompt.format(
                name="GPT",
                conversation="\n".join(conversation)
            )
        }
    ]

    response = openai.chat.completions.create(
        model=gpt_model,
        messages=messages
    )

    return response.choices[0].message.content

call_gpt()

def call_ollama():
    messages = [
        {"role": "system", "content": ollama_system},
        {
            "role": "user",
            "content": user_prompt.format(
                name="Ollama",
                conversation="\n".join(conversation)
            )
        }
    ]

    response = ollama.chat.completions.create(
        model=ollama_model,
        messages=messages
    )

    return response.choices[0].message.content

call_ollama()

def call_gemini():
    messages = [
        {"role": "system", "content": gemini_system},
        {
            "role": "user",
            "content": user_prompt.format(
                name="Gemini",
                conversation="\n".join(conversation)
            )
        }
    ]

    response = gemini.chat.completions.create(
        model=gemini_model,
        messages=messages
    )

    return response.choices[0].message.content

for i in range(5):

    gpt_reply = call_gpt()
    conversation.append(f"GPT: {gpt_reply}")
    print(f"GPT:\n{gpt_reply}\n")

    gemini_reply = call_gemini()
    conversation.append(f"Gemini: {gemini_reply}")
    print(f"Gemini:\n{gemini_reply}\n")

    ollama_reply = call_ollama()
    conversation.append(f"Ollama: {ollama_reply}")
    print(f"Ollama:\n{ollama_reply}\n")
