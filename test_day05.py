
from studybuddy1.chains import make_flashcards, make_quiz


# ==================================
# PART 1: FLASHCARD GENERATION
# ==================================

print("\n===== STUDYBUDDY FLASHCARDS =====\n")

flashcards = make_flashcards("Python basics")

print("TOPIC:", flashcards.topic)

for i, card in enumerate(flashcards.cards, start=1):
    print(f"\nFlashcard {i}")
    print("Q:", card.question)
    print("A:", card.answer)


# ==================================
# PART 2: QUIZ GENERATION
# ==================================

questions = make_quiz("Python basics")

score = 0

print("\n===== STUDYBUDDY QUIZ =====\n")

for i, q in enumerate(questions, start=1):

    if len(q.options) != 4:
        raise ValueError("Each question must have 4 options!")

    if not 0 <= q.correct_index <= 3:
        raise ValueError("Invalid correct answer index!")

    print(f"\nQuestion {i}: {q.question}")

    for j, option in enumerate(q.options):
        print(f"{j}. {option}")

    while True:
        try:
            answer = int(input("Enter your answer (0-3): "))

            if answer in range(4):
                break

            print("Enter a number between 0 and 3.")

        except ValueError:
            print("Please enter a valid number.")

    if answer == q.correct_index:
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer!")
        print("Correct answer:", q.options[q.correct_index])


# ==================================
# PART 3: FINAL SCORE
# ==================================

print("\n===== QUIZ RESULT =====")
print(f"Your score: {score}/{len(questions)}")
