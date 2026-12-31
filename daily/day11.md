
# Day 11 – Retrieval-Augmented Generation (RAG)

## 1. What I Learned

Today I explored Retrieval-Augmented Generation (RAG), which allows an LLM to answer questions using external documents instead of relying only on its built-in knowledge.

Key concepts:
- Closed-book vs open-book answering.
- Retrieve, Augment and Generate.
- Grounding answers using retrieved context.
- Displaying document sources.
- Handling questions that are not covered by the notes.

## 2. Implementation

Created `studybuddy/rag.py` with:

- `create_rag_chain()` – builds the RAG pipeline.
- `retrieve_relevant_docs()` – retrieves and filters document chunks.
- `format_docs()` – prepares context for the LLM.
- `get_sources()` – extracts source filenames and page numbers.
- `ask_notes()` – returns the answer and its sources.

The pipeline uses:
- Groq for answer generation.
- Hugging Face for embeddings.
- ChromaDB for vector storage.
- LangChain for retrieval and prompt orchestration.

## 3. Retrieval Improvements

Initially, some weakly related passages appeared in the source list.

I tested Chroma's raw L2 distances and introduced two configurable filters:

- Maximum best-match distance: 1.4
- Maximum distance gap from the best result: 0.25

These values were calibrated using the current Day 11 test questions.

This improved source relevance and prevented unrelated passages from appearing in the tested AI-agent question.

## 4. Seven-Question Evaluation

### Questions Answerable from Notes

| Question | Result |
|---|---|
| What is an AI agent and what does it do? | Passed |
| What are the important components of an AI agent? | Passed |
| What is the ReAct framework? | Passed |
| How does ReAct combine reasoning and acting? | Passed |
| How does ReAct use external feedback and observations? | Passed |

### Questions Not Covered by Notes

| Question | Expected response | Result |
|---|---|---|
| What is the chemical formula of glucose? | I don't know from these notes. | Passed |
| Who won the 2024 UEFA Champions League? | I don't know from these notes. | Passed |

**Evaluation: 7/7 tests passed.**

## 5. Streamlit Integration

Added an Ask my notes workspace to the existing StudyBuddy application.

Features:
- Ask questions about stored documents.
- Receive context-grounded answers.
- View source filenames and PDF page numbers.
- See an honest "I don't know from these notes" response when the notes do not contain the answer.

Existing Chat, Explain, Flashcards and Documents features were preserved.

## 6. Key Takeaways

- RAG connects document retrieval with LLM answer generation.
- Grounded context helps reduce unsupported answers.
- Source references make answers easier to verify.
- Retrieval filtering improves the relevance of context.
- An AI assistant should acknowledge when information is missing.

## 7. Day 11 Status

Completed the RAG pipeline, evaluated seven questions, improved source filtering and integrated Ask my notes into the Streamlit application.

StudyBuddy now supports document-grounded question answering.

**StudyBuddy v0.2 – RAG Integration**
