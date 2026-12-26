
from studybuddy.chat import chat

history = []

print("===== STUDYBUDDY DAY 6 TEST =====")
print("Type 'exit' to stop.\n")

while True:
    user_text = input("You: ")

    if user_text.lower() == "exit":
        print("StudyBuddy: Happy learning!")
        break

    reply, history = chat(history, user_text)

    print("\nStudyBuddy:", reply, "\n")
