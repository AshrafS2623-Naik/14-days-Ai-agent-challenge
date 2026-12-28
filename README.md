
# StudyBuddy 📚

Your Personal AI Study Companion

StudyBuddy is an AI-powered study assistant designed to help learners understand concepts, revise topics, and practice through interactive flashcards.

Built with Python, LangChain, and Streamlit as part of the 14 Days of AI Agents Challenge.


// Features

- **AI Chat:** Ask questions and maintain conversational context.
- **Explain:** Get simple explanations and three revision points.
- **Flashcards:** Generate five structured flashcards for any topic.
- **Personalized Learning:** Beginner, Intermediate, and Advanced levels.
- **Multiple LLM Providers:** Supports Groq and Ollama.
- **Conversation History:** Maintains recent chat history using Streamlit session state.

// Tech Stack

- Python
- Streamlit
- LangChain
- Groq
- Ollama
- Pydantic


// Getting Started
1. Clone the repository

```bash
git clone https://github.com/AshrafS2623-Naik/14-days-Ai-agent-challenge.git
cd 14-days-Ai-agent-challenge
```

2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Configure environment variables

Create a `.env` file in the project root.

For Groq:

```env
LLM_PROVIDER=groq
GROQ_API_KEY=your_groq_api_key
```

For Ollama:

```env
LLM_PROVIDER=ollama
```

Keep your API key private. Never commit `.env` to GitHub.

5. Run StudyBuddy

```bash
streamlit run app.py
```

// Project Structure

```text
14-Days-of-AI-Agents/
│
├── assets/
│   └── studybuddy-preview.png
│
├── daily/
├── studybuddy/
│   ├── llm.py
│   ├── chat.py
│   ├── chains.py
│   └── schemas.py
│
├── app.py
├── chat_app.py
├── main.py
├── requirements.txt
└── README.md
```

// Current Version

**StudyBuddy v0.1**

Initial Streamlit web application with AI chat, topic explanations, and flashcard generation.

---

Built with curiosity and a passion for learning.
