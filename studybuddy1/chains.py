
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy1.llm import get_llm

# Initialize the LLM
llm = get_llm()

# Step 1: Explanation prompt template
explain_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are a helpful teacher. Explain topics according to the student's learning level."),
    ("human",
     "Explain {topic} at a {level} level.")
])

# Build explain_chain
explain_chain = explain_prompt | llm | StrOutputParser()


# Step 2: Study revision prompt template
study_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are a study assistant. Create exactly three clear and useful revision points."),
    ("human",
     "Convert the following explanation into three revision points:\n\n{explanation}")
])

# Build study_chain (two-step workflow)
study_chain = (
    {
        "explanation": explain_chain,
        "topic": lambda x: x["topic"],
        "level": lambda x: x["level"]
    }
    | study_prompt
    | llm
    | StrOutputParser()
)
