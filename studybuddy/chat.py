from studybuddy1.llm import get_llm
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

# Connect to LLM
llm = get_llm()

# StudyBuddy persona
SYSTEM_MESSAGE = SystemMessage(
    content="""
    You are StudyBuddy, a friendly and encouraging study assistant.

    Rules:
    1. Explain concepts in simple language.
    2. Encourage the learner.
    3. Be patient and supportive.
    4. Ask a check-your-understanding question
       at the end of explanations.
    5. Do not make up information.
    """
)


def chat(history, user_text):

    # Initialize history if empty
    if not history:
        history = [SYSTEM_MESSAGE]

    # Add user message
    history.append(HumanMessage(content=user_text))

    # Keep system message and last 4 messages
    trimmed_history = [history[0]] + history[-4:]

    # Get LLM response
    response = llm.invoke(trimmed_history)

    reply = response.content

    # Add assistant response
    history.append(AIMessage(content=reply))

    return reply, history
