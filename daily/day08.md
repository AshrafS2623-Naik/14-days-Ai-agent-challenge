# Day 08 - Document Loaders & Summarisation

// Overview

Today I upgraded StudyBuddy with document-reading and summarisation capabilities.
I explored how LLM applications can load information from different sources and summarise long documents efficiently.

// What I Learned

- LangChain Documents contain page_content and metadata.
- Document loaders extract content from PDFs, text files and web pages.
- Large documents may exceed an LLM's context window.
- Stuff summarisation sends the complete text in one prompt.
- Map-Reduce divides long documents into chunks, summarises them individually and combines the results.
- API rate limits can affect multi-step summarisation workflows.

// Document Loading Experiment

|  Source              | Loader        | Documents Loaded |
|                   ---|            ---|              ---:|
| ReAct research paper | PyPDFLoader   |      33          |
| AI Agents study notes| TextLoader    |       1          |
| ReAct website        | WebBaseLoader |       1          |

Total local documents: 34

Total sources including website: 3

// Summarization Experiment

1. Stuff Method

Input: ReAct website
Processing time: 48.95 seconds
Observations:
- Generated five concise bullet points.
- Covered the ReAct framework, performance and applications.
- Suitable for relatively short documents.
- Faster because the document is sent in a single LLM request.

2. Map-Reduce Method

Input: ReAct research paper (33 pages)

Processing time: Approximately 15-20 minutes.

Implementation:
- Split the extracted PDF content into chunks.
- Summarised each chunk separately.
- Combined the chunk summaries using a reduce step.
- Added sequential processing and rate-limit retries.

Observations:
- Produced a more detailed technical summary.
- Captured reasoning-action synergy, benchmark results,
  ablation studies and limitations.
- Required considerably more processing time.
- Groq token-per-minute limits affected execution.

// Performance Comparison

| Method                                | Processing Time       |
|                                    ---|                   ---:|
| Stuff                                 | 48.95 seconds         |
| Initial sequential Map-Reduce         | 1,284.04 seconds      |
| Optimised rate-limit-aware Map-Reduce | Approx. 15-20 minutes |

Note: Different source documents were used, so this was
an observational comparison rather than a controlled
test of summary completeness.

// StudyBuddy Project Updates

Created:
- studybuddy/loaders.py
- Document loading functions
- Stuff summarisation chain
- Map-Reduce summarisation workflow

Updated:
- studybuddy/chains.py
- app.py
- requirements.txt

New application features:
- PDF and TXT uploads.
- Web page importing.
- Document library and metadata inspection.
- Stuff and Map-Reduce selection.
- Summary generation and Markdown download.
- Three-panel document workspace.

// Challenges Faced

- PDF text extraction produced some garbled content.
- Groq returned HTTP 429 token-per-minute errors.
- Concurrent requests exceeded the available TPM limit.
- Sequential processing with retry handling improved reliability,
  but remained relatively slow.

// Key Takeaway

Stuff summarisation is efficient for short documents,
while Map-Reduce makes long-document summarisation possible
by processing smaller sections and combining their summaries.

The best approach depends on document length, context limits,
processing cost and the required level of detail.

// Day 08 Status

Document loaders: Completed
Stuff summarisation: Tested
Map-Reduce summarisation: Tested
Streamlit document workspace: Implemented

