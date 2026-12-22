# Day 2 – Connecting to an LLM using LangChain and Groq

## What I Learned

1. Understanding Python virtual environments and their importance in managing project dependencies.
2. Introduction to LangChain and how it simplifies interaction with different LLMs.
3. Understanding how LLM APIs work and why API keys must be kept secure using environment variables.
4. Understanding system, human and AI messages.
5. Learning about model settings such as model name, temperature and maximum tokens.

## Tasks Completed

- Created a Python virtual environment using `python -m venv .venv`.
- Installed LangChain, LangChain-Groq and python-dotenv.
- Configured the Groq API key using a `.env` file.
- Created `studybuddy/llm.py` with a `get_llm()` function.
- Successfully generated my first LLM response using Groq and LangChain.
- Experimented with three different system-message personalities.
- Compared responses using temperature 0 and temperature 1.

## Experiment Observations

**Patient Teacher:** The first attempt returned an empty response and needs further testing.

**Strict Examiner:** Provided a detailed, technical and structured explanation of LLMs.

**Cricket Friend:** Explained LLM concepts using cricket analogies, making technical concepts easier to relate to.

**Temperature Experiment:**

- Temperature 0 produced a structured explanation using a cookbook analogy.
- Temperature 1 produced a different explanation using a library analogy.

The experiment demonstrated how system messages influence the response style and how temperature can influence the variation in generated responses.

## Project Progress

Started integrating an LLM into StudyBuddy using LangChain and Groq.

## Day 2 Status

First successful LLM API call completed. Further testing and documentation are in progress.