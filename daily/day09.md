
# Day 09 - Text Splitting and Embeddings

## Overview

Today I explored how documents can be divided into smaller chunks
and converted into numerical vectors using Hugging Face embeddings.

## What I Learned

- Why long documents are split into smaller chunks.
- RecursiveCharacterTextSplitter.
- Chunk size and overlap.
- Semantic embeddings.
- Cosine similarity.
- Local Hugging Face embedding models.

## Experiment 1: Chunk Size Comparison

Documents loaded: 34

| Chunk Size | Overlap | Generated Chunks |
|---|---:|---:|
| 300 | 60 | 455 |
| 1000 | 200 | 148 |
| 2000 | 400 | 80 |

### Observations

- 300 characters generated many small chunks.
- 1000 characters provided a reasonable balance.
- 2000 characters generated fewer, larger chunks.
- Some chunks at 1000 and 2000 characters ended
  in the middle of sentences.

### Selected Configuration

Chunk size: 1000

Chunk overlap: 200

Reason: A practical balance between context preservation,
manageable chunk counts and text fragmentation.

## Experiment 2: Hugging Face Embeddings

Model:
sentence-transformers/all-MiniLM-L6-v2

Total sentences: 6

Vector dimensions: 384

Total pairwise comparisons: 15

### Cosine Similarity Results

| Sentence Pair | Similarity |
|---|---:|
| AI 1 vs AI 2 | 0.5890 |
| AI 1 vs AI 3 | 0.6164 |
| AI 2 vs AI 3 | 0.5488 |
| AI 1 vs Dogs | 0.0493 |
| AI 1 vs Tax | -0.0786 |
| AI 1 vs Cricket | 0.1262 |
| AI 2 vs Dogs | 0.1095 |
| AI 2 vs Tax | 0.0256 |
| AI 2 vs Cricket | 0.1737 |
| AI 3 vs Dogs | 0.0752 |
| AI 3 vs Tax | -0.0502 |
| AI 3 vs Cricket | 0.1166 |
| Dogs vs Tax | 0.1325 |
| Dogs vs Cricket | 0.1749 |
| Tax vs Cricket | -0.0325 |

### Observations

- Related AI-agent sentences showed higher similarity.
- Unrelated topics generally showed lower similarity.
- Sentence 1 and Sentence 3 had the highest similarity: 0.6164.
- Semantic similarity does not require identical wording.
- Similarity scores are measures of closeness, not probabilities.

## Project Implementation

Created:

- studybuddy/kb.py
- test_chunking.py
- test_embeddings.py
- test_kb.py

Implemented:

- split_docs()
- get_embeddings()
- Local Hugging Face embedding generation.
- Configurable chunk size and overlap.

## Key Takeaway

Text splitting prepares documents for efficient processing,
while embeddings allow applications to compare semantic meaning.

These concepts are important foundations for
Retrieval-Augmented Generation (RAG).

## Day 09 Status

Chunking experiment: Completed

Embedding experiment: Completed

Cosine similarity: Completed

Knowledge-base module: Implemented

GitHub update: Pending
