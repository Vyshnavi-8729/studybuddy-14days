from studybuddy1.llm import get_llm

question = "Explain Artificial Intelligence in simple words."

for temp in [0, 1]:
    llm = get_llm()
    llm.temperature = temp

    print(f"\nTemperature: {temp}")

    reply = llm.invoke([
        ("human", question)
    ])

    print(reply.content)