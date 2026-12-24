
# Day 04 – Building AI Workflows with LangChain

// What I Learned

- Lang Chain Expression Language connects components using the pipe (|) operator.
- StrOutputParser converts AI messages into plain text.
- Workflows follow predefined steps, while agents allow the model to decide which steps and tools to use.
- The .batch() method processes multiple inputs through a chain.

// What I Built

Created `studybuddy/chains.py` with two reusable chains.

// 1. Explain Chain

Input: Topic and learning level.
Output: A simple explanation under 120 words.

// 2. Study Chain

A two-step workflow:
1. Generate an explanation using explain_chain.
2. Convert the explanation into exactly three revision points.

// Batch Processing

Tested the workflow with three AI concepts:

- Tokens in LLMs
- Temperature in LLMs
- Context Window in LLMs

All three inputs were processed successfully using `.batch()`.

// Workflow Architecture

Input (Topic + Level)
        |
        v
Explain Prompt
        |
        v
LLM
        |
        v
StrOutputParser
        |
        v
Revision Prompt
        |
        v
LLM
        |
        v
StrOutputParser
        |
        v
Three Revision Points

// Workflow vs Agent

A workflow follows predefined steps, whereas an agent lets the model decide which steps and tools to use.

// Key Takeaway

I learned how to build reusable, multi-step AI workflows using LangChain Expression Language (LCEL), prompt templates, output parsers, and batch processing.

// Technologies

Python, LangChain, LCEL, Groq, GPT-OSS 120B