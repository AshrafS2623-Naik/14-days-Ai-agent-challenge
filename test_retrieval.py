
from studybuddy.kb import build_index, get_retriever


# --------------------------------------------------
# 1. LOAD THE EXISTING CHROMA INDEX
# --------------------------------------------------

print("\nLoading StudyBuddy knowledge base...")

store = build_index()

print("Knowledge base loaded successfully!")
print("Total stored chunks:", len(store.get()["ids"]))


# --------------------------------------------------
# 2. HELPER FUNCTION TO DISPLAY SEARCH RESULTS
# --------------------------------------------------

def show_results(title, documents):
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)

    if not documents:
        print("No results found.")
        return

    for i, doc in enumerate(documents, start=1):

        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page")

        # PyPDFLoader stores page numbers using zero-based indexing.
        if page is not None:
            page_number = int(page) + 1
        else:
            page_number = "N/A"

        preview = doc.page_content[:250].replace("\n", " ")

        print(f"\nResult {i}")
        print(f"Source: {source}")
        print(f"Page: {page_number}")
        print(f"Content: {preview}")


# --------------------------------------------------
# 3. FIVE SEMANTIC SEARCH QUESTIONS
# --------------------------------------------------

questions = [
    "What is an AI agent and how does it work?",

    "What is the ReAct framework in language models?",

    "How does ReAct combine reasoning and acting?",

    "How does ReAct use external tools and observations to solve tasks?",

    "How does ReAct compare with chain-of-thought prompting?"
]


# --------------------------------------------------
# 4. RETRIEVE CHUNKS FOR ALL FIVE QUESTIONS
# --------------------------------------------------

print("\n\n" + "#" * 65)
print("PART 1: FIVE-QUESTION SEMANTIC SEARCH")
print("#" * 65)

retriever = get_retriever(
    store,
    k=4,
    search_type="similarity"
)

for number, question in enumerate(questions, start=1):

    print(f"\n\nQUESTION {number}: {question}")

    results = retriever.invoke(question)

    show_results(
        "TOP 4 MATCHING CHUNKS",
        results
    )


# --------------------------------------------------
# 5. EXTRA CHECK: EXTERNAL TOOL USAGE
# --------------------------------------------------

print("\n\n" + "#" * 65)
print("PART 2: EXTERNAL TOOL USAGE CHECK")
print("#" * 65)

tool_question = (
    "How does ReAct interact with external environments "
    "through actions and observations? Explain how an agent "
    "uses tools such as web search and receives feedback "
    "from the environment."
)

tool_results = get_retriever(
    store,
    k=4,
    search_type="similarity"
).invoke(tool_question)

show_results(
    "EXTERNAL TOOL USAGE RESULTS",
    tool_results
)


# --------------------------------------------------
# 6. COMPARE k=2 WITH k=6
# --------------------------------------------------

print("\n\n" + "#" * 65)
print("PART 3: COMPARISON OF k=2 AND k=6")
print("#" * 65)

comparison_question = (
    "How does the ReAct framework combine reasoning "
    "and acting to solve complex tasks?"
)

results_k2 = get_retriever(
    store,
    k=2,
    search_type="similarity"
).invoke(comparison_question)

results_k6 = get_retriever(
    store,
    k=6,
    search_type="similarity"
).invoke(comparison_question)

show_results(
    "NORMAL SIMILARITY SEARCH - k=2",
    results_k2
)

show_results(
    "NORMAL SIMILARITY SEARCH - k=6",
    results_k6
)


# --------------------------------------------------
# 7. COMPARE SIMILARITY SEARCH WITH MMR
# --------------------------------------------------

print("\n\n" + "#" * 65)
print("PART 4: SIMILARITY SEARCH VS MMR")
print("#" * 65)

similarity_results = get_retriever(
    store,
    k=4,
    search_type="similarity"
).invoke(comparison_question)

mmr_results = get_retriever(
    store,
    k=4,
    search_type="mmr",
    fetch_k=20
).invoke(comparison_question)

show_results(
    "NORMAL SIMILARITY SEARCH",
    similarity_results
)

show_results(
    "MMR SEARCH - DIVERSE RESULTS",
    mmr_results
)


# --------------------------------------------------
# 8. COMPLETION SUMMARY
# --------------------------------------------------

print("\n\n" + "=" * 65)
print("DAY 10 RETRIEVAL EXPERIMENT COMPLETED")
print("=" * 65)

print("Five main questions tested.")
print("External tool usage checked separately.")
print("Compared k=2 with k=6.")
print("Compared similarity search with MMR.")
print("Chroma index remains stored locally.")
