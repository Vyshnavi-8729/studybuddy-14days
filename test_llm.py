

from studybuddy1.llm import get_llm
llm = get_llm()

reply = llm.invoke([
    ("system", "You are a patient teacher for absolute beginners."),
    ("human", "Explain what an LLM is in 3 short lines.")
])

print(reply.content)