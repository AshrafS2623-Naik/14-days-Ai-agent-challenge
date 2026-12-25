from studybuddy.chains import make_flashcards, make_quiz

# Generate Flashcards
print("\n===== FLASHCARDS =====")

flashcards = make_flashcards("Artificial Intelligence")

for i, card in enumerate(flashcards.cards, 1):
    print(f"\n{i}. Q: {card.question}")
    print(f"   A: {card.answer}")


# Generate Quiz
print("\n===== QUIZ QUESTIONS =====")

quiz = make_quiz("Artificial Intelligence")

for i, question in enumerate(quiz.questions, 1):
    print(f"\n{i}. {question.question}")

    for j, option in enumerate(question.options):
        print(f"   {j}. {option}")

    print("Correct Index:", question.correct_index)