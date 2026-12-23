from studybuddy1.llm import get_llm

llm = get_llm()

personalities = [
    "You are a patient teacher.",
    "You are a strict examiner.",
    "You are a friendly cricket fan."
]

for personality in personalities:
    print("\nPersonality:", personality)

    reply = llm.invoke([
        ("system", personality),
        ("human", "Explain what an LLM is in 3 short lines.")
    ])

    print(reply.content)

print(reply.content)
