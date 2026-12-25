from studybuddy.chains import make_quiz

quiz = make_quiz("Artificial Intelligence")

score = 0

print("\n===== STUDYBUDDY QUIZ =====")
print("Answer the following questions!\n")

for i, q in enumerate(quiz.questions, 1):

    # Validate question data
    if len(q.options) != 4 or not 0 <= q.correct_index <= 3:
        print("Invalid question data!")
        continue

    print(f"\nQ{i}. {q.question}")

    for j, option in enumerate(q.options):
        print(f"{j}. {option}")

    try:
        answer = int(input("\nEnter your answer (0-3): "))

        if answer not in range(4):
            print("Invalid option!")
        elif answer == q.correct_index:
            print("Correct answer!")
            score += 1
        else:
            print("Incorrect answer!")

    except ValueError:
        print("Please enter a valid number.")

print("\n===== QUIZ RESULT =====")
print(f"Your Score: {score}/{len(quiz.questions)}")
print("Thank you for playing!")