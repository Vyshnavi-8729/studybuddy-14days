
# Day 6 – Giving StudyBuddy Memory

## What I Learned

1. LLMs are stateless.
2. Chat history maintains previous conversations.
3. Every request must include relevant conversation history.
4. Longer history consumes more tokens.
5. Trimming helps control token usage.
6. System messages define the assistant's persona.

## Experiment 1 – Without Trimming

- Told StudyBuddy my name: Vyshu.
- Shared my exam date: January 15.
- Asked unrelated questions.
- Asked StudyBuddy to recall my details.

Result: StudyBuddy remembered my name and exam date.

## Experiment 2 – With Trimming

- Kept the system message.
- Sent only the last four messages.
- Repeated the memory test.

Result: StudyBuddy forgot my name and exam date because the earlier messages were removed from the request.

## Key Takeaway

LLMs do not automatically remember previous conversations.
We must maintain and send chat history with every request.

History trimming reduces token usage but can remove important context.

## Experiment 3 – Testing the Chat Function

- Created `studybuddy/chat.py`.
- Implemented a reusable chat function.
- Tested multi-turn conversations.
- StudyBuddy remembered my name and learning topics.
- After history trimming, it could no longer recall my name.

## Final Observation

The chat function successfully maintains conversation context.
Trimming controls the amount of history sent to the LLM.