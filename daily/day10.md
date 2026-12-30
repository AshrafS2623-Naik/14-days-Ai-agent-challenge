# Day 10 – Vector Stores and Semantic Search

## 1. What I Learned

Today I explored vector databases and semantic search.

Topics covered:
- Vector stores and vector databases.
- Chroma for local vector storage.
- Semantic search using embeddings.
- Persistent storage to avoid re-indexing documents.
- Retrievers and the `k` parameter.
- Maximum Marginal Relevance (MMR).

## 2. Implementation

Used:
- ChromaDB
- LangChain Chroma integration
- Hugging Face `all-MiniLM-L6-v2`
- Existing document splitters and loaders.

Updated `studybuddy/kb.py` with:

- `split_docs()` – splits documents into chunks.
- `get_embeddings()` – loads the embedding model.
- `build_index()` – creates or reuses the persistent Chroma index.
- `get_retriever()` – creates similarity or MMR retrievers.

The vector database is stored locally in `chroma_db/`.

Added `chroma_db/` to `.gitignore` to prevent uploading the database to GitHub.

## 3. Indexing and Persistence Experiment

Initial indexing:
- Documents loaded: 34
- Chunks stored: 148

After running `build_index()` again:
- Chunks stored: 148

Observation: The existing index was reused without adding duplicate chunks.

## 4. Five-Question Semantic Search Challenge

| Question | Best result | Assessment |
|---|---|---|
| What is an AI agent and how does it work? | ai_agents_notes.txt | Relevant |
| What is the ReAct framework in language models? | ReAct paper, page 1; supporting result on page 4 | Relevant |
| How does ReAct combine reasoning and acting? | ReAct paper, pages 2–3 | Relevant |
| How does ReAct use external tools and observations? | ReAct paper, pages 5 and 8 | Partially relevant |
| How does ReAct compare with chain-of-thought prompting? | ReAct paper, page 5 | Relevant |

Manual review: Four questions returned clearly relevant top results. The external-tool question needs further refinement and verification.

## 5. Comparing k=2 and k=6

Question:
How does the ReAct framework combine reasoning and acting to solve complex tasks?

- k=2 returned 2 chunks.
- k=6 returned 6 chunks.
- Both searches returned the same first two results.
- k=6 provided four additional chunks for more context.

Observation: A larger k value provides more context, but can also introduce less relevant passages.

## 6. Similarity Search vs MMR

Normal similarity search returned passages from pages:
2, 5, 9 and 3.

MMR returned passages from pages:
2, 5, 15 and 8.

Observation:
- Similarity search prioritises the closest semantic matches.
- MMR aims to balance relevance and diversity.
- MMR selected different passages, reducing repetition in the results.

## 7. Key Takeaways

- Chroma stores document embeddings for semantic retrieval.
- Persistence allows the index to be reused across runs.
- Retrievers return relevant document chunks for a question.
- The k value controls how many chunks are returned.
- MMR helps retrieve diverse passages rather than repetitive results.
- Semantic search finds related content even when the wording differs.

## 8. Files Updated

- `studybuddy/kb.py`
- `test_retrieval.py`
- `daily/day10.md`
- `requirements.txt`
- `.gitignore`

## 9. Day 10 Status

Completed Chroma indexing, persistence testing, five-question semantic search, k comparison and MMR experimentation.