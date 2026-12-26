
from studybuddy1.llm import get_llm
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

llm = get_llm()

history = [
    SystemMessage(
        content="You are StudyBuddy, a friendly and encouraging study assistant."
    )
]

print("===== STUDYBUDDY MEMORY EXPERIMENT =====")
print("Type 'exit' to stop.\n")

while True:
    user_text = input("You: ")

    if user_text.lower() == "exit":
        break

    history.append(HumanMessage(content=user_text))

    response = llm.invoke(history)

    reply = response.content
    print("\nStudyBuddy:", reply, "\n")

    history.append(AIMessage(content=reply))
