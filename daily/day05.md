# Day 5 – Structured Output: Flashcards and Quizzes

**Date:** 25/12/2026

## What I learned
- Why structured output is better than free text.
- Pydantic models using `BaseModel` and `Field`.
- Using LangChain's `with_structured_output()`.
- Validating generated data.
- Generating flashcards and multiple-choice quizzes.

## What I implemented
- Created `Flashcard` and `FlashcardSet` schemas.
- Created the `QuizQuestion` schema.
- Implemented `make_flashcards(topic)`.
- Implemented `make_quiz(topic)`.
- Added validation for four options and the correct answer index.
- Built an interactive terminal quiz with score calculation.

## Testing
- Successfully generated five flashcards.
- Generated three quiz questions.
- Tested answer selection and score calculation.

## Key takeaway
Structured output makes LLM responses predictable and easier to integrate into real-world applications.