

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy1.llm import get_llm
from studybuddy1.schemas import FlashcardSet, QuizSet


# Get the language model
llm = get_llm()


# DAY 4: Explanation prompt
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}.")
])

explain_chain = explain_prompt | llm | StrOutputParser()


# DAY 4: Revision points prompt
points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into exactly 3 short revision bullet points:\n\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)


# DAY 5: Generate five flashcards
def make_flashcards(topic):

    card_maker = get_llm().with_structured_output(
        FlashcardSet,
        method="json_mode"
    )

    result = card_maker.invoke(
        f"""
        Create exactly 5 beginner flashcards about {topic}.
        Each flashcard must have a short question and one-line answer.
        Return the topic and cards in valid JSON.
        """
    )

    return result


# DAY 5: Generate three quiz questions
def make_quiz(topic):

    quiz_maker = get_llm().with_structured_output(
        QuizSet,
        method="json_mode"
    )

    result = quiz_maker.invoke(
        f"""
        Create exactly 3 beginner multiple-choice questions about {topic}.

        Each question must have exactly 4 options.
        correct_index must be between 0 and 3.
        Ensure the selected correct answer is actually correct.

        Return valid JSON with a questions field.
        """
    )

    return result.questions

