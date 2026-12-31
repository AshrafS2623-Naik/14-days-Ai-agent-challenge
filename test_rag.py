
from studybuddy.rag import create_rag_chain, ask_notes


# --------------------------------------------------
# 1. INITIALISE THE RAG CHAIN
# --------------------------------------------------

print("\nLoading StudyBuddy RAG pipeline...")

rag_chain = create_rag_chain(k=3)

print("RAG pipeline ready!")


# --------------------------------------------------
# 2. FIVE QUESTIONS ANSWERABLE FROM OUR DOCUMENTS
# --------------------------------------------------

answerable_questions = [
    "What is an AI agent and what does it do?",

    "What are the important components of an AI agent?",

    "What is the ReAct framework?",

    "How does ReAct combine reasoning and acting?",

    "How does ReAct use external feedback and observations?"
]


# --------------------------------------------------
# 3. TWO QUESTIONS NOT COVERED BY OUR DOCUMENTS
# --------------------------------------------------

unanswerable_questions = [
    "What is the chemical formula of glucose?",

    "Who won the 2024 UEFA Champions League?"
]


# --------------------------------------------------
# 4. HELPER FUNCTION TO TEST QUESTIONS
# --------------------------------------------------

def run_test(title, questions):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)

    for number, question in enumerate(questions, start=1):

        print(f"\nQUESTION {number}: {question}")

        try:
            result = ask_notes(question, rag_chain)

            print("\nSTUDYBUDDY'S ANSWER:")
            print(result["answer"])

            print("\nSOURCES:")

            if result["sources"]:
                for source in result["sources"]:
                    print(
                        f"- {source['source']} | "
                        f"{source['page_label']}"
                    )
            else:
                print("- No sources cited.")

        except Exception as error:
            print(f"\nERROR: {error}")
            raise


# --------------------------------------------------
# 5. RUN THE SEVEN TESTS
# --------------------------------------------------

run_test(
    "PART 1: QUESTIONS ANSWERABLE FROM NOTES",
    answerable_questions
)

run_test(
    "PART 2: QUESTIONS NOT COVERED BY NOTES",
    unanswerable_questions
)


# --------------------------------------------------
# 6. COMPLETION
# --------------------------------------------------

print("\n" + "=" * 70)
print("DAY 11 RAG EVALUATION COMPLETED")
print("=" * 70)
