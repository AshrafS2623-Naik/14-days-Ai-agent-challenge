
# Day 07 - Building StudyBuddy with Streamlit

// Overview

Day 07 was a mini-project day. I converted my terminal-based AI study assistant, StudyBuddy, into a web application using Streamlit.

// What I Learned

- Streamlit helps build interactive web applications using Python.
- `st.chat_input()` accepts user messages.
- `st.chat_message()` displays chat messages.
- `st.session_state` preserves conversation history across Streamlit reruns.
- Sidebar components help organize application tools.
- API keys should be stored securely in environment variables.

// Features Implemented

1. AI Chat
- Interactive chat interface.
- Reuses Day 06 conversation history.
- Maintains StudyBuddy's custom personality.
- Uses Streamlit session state.

2. Explain
- Accepts a topic and learning level.
- Uses the existing `study_chain`.
- Generates explanations and three revision points.

3. Flashcards
- Generates five structured flashcards.
- Uses LangChain structured output and Pydantic.
- Displays each question in an expandable card.

// Tech Stack

- Python
- Streamlit
- LangChain
- Groq
- Ollama
- Pydantic

// Implementation Files

- `app.py` - Streamlit application.
- `studybuddy/chat.py` - Chat history and personality.
- `studybuddy/chains.py` - Explanation and flashcard workflows.
- `studybuddy/schemas.py` - Structured output schemas.
- `requirements.txt` - Project dependencies.

// Testing

Successfully tested:
- AI chat with conversation history.
- Topic explanation using Neural Networks.
- Flashcard generation using Python Basics.
- Streamlit session state and interactive components.


// Challenge Faced
Managing conversation history across Streamlit reruns using `st.session_state` was an important learning experience.

// Key Takeaway

Streamlit makes it possible to turn Python-based AI workflows into interactive web applications without building a frontend from scratch.

// Release

**StudyBuddy v0.1**

Git tag: `v0.1`

GitHub Repository:
https://github.com/AshrafS2623-Naik/14-days-Ai-agent-challenge
