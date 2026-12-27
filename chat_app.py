from studybuddy.chat import chat, SYSTEM_MESSAGE

history = [SYSTEM_MESSAGE]

print("\nStudyBuddy: Assalamualaikum! I'm StudyBuddy.")
print("StudyBuddy: Your personal AI study companion.")
print("StudyBuddy: Let's learn something together!")
print("\nType 'exit' to end the conversation.\n")

while True:
    user_text = input("You: ")

    if user_text.lower().strip() in {"exit", "quit"}:
        print("StudyBuddy: Take care! Happy learning!")
        break

    reply, history = chat(
        history,
        user_text,
        max_messages=10
    )

    print("\nStudyBuddy:", reply, "\n")