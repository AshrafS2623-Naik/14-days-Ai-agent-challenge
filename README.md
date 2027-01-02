# StudyBuddy

### Your Personal AI Study Companion

StudyBuddy is an AI-powered study assistant that helps learners understand concepts, revise topics, generate flashcards, and summarise study materials.

Built with Python, LangChain and Streamlit as part of the **14 Days of AI Agents Challenge**.

## Application Preview

### Day 08 — Document Intelligence

![StudyBuddy Day 08](assets/Day08-preview.png)

### Day 07 — Original StudyBuddy Interface

![StudyBuddy Day 07](assets/Day07-preview.png)

## Features

### AI Learning
- **AI Chat:** Conversational study assistance with history management.
- **Explain:** Understand technical topics with simple explanations and revision points.
- **Flashcards:** Generate five structured flashcards for active recall.

### Document Intelligence
- **PDF Loading:** Extract text and metadata from PDF pages.
- **Text Loading:** Read TXT study notes.
- **Web Loading:** Import content from public web pages.
- **Document Library:** Browse loaded documents and inspect metadata.
- **Stuff Summarisation:** Summarise short documents in one LLM request.
- **Map-Reduce Summarisation:** Process long documents in chunks and combine their summaries.
- **Export:** Download generated summaries as Markdown.

### Personalised Learning
- Beginner, Intermediate and Advanced learning levels.
- Custom StudyBuddy personality.
- Recent conversation history.

## Tech Stack

| Technology    | Purpose             |
|            ---|                  ---|
| Python        | Core programming    |
| Streamlit     | Web application     |
| LangChain     | LLM workflows       |
| Groq          | Cloud LLM inference |
| Ollama        | Local LLM inference |
| Pydantic      | Structured outputs  |
| PyPDF         | PDF processing      |
| BeautifulSoup | Web-page parsing    |



## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/AshrafS2623-Naik/14-days-Ai-agent-challenge.git

cd 14-days-Ai-agent-challenge
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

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

Use only one `LLM_PROVIDER` setting at a time.

Keep your API key private. Never upload `.env` to GitHub.

### 5. Run StudyBuddy

```bash
streamlit run app.py
```

## Summarisation Methods

### Stuff

Combines the complete document into one prompt.

Best suited for shorter documents that fit within the model's context window.

### Map-Reduce

Divides a long document into smaller chunks, summarises each chunk, and combines the intermediate summaries.

Best suited for longer documents.

## Sample Study Materials

The `data/` folder contains:

- `react_paper.pdf` — ReAct research paper.
- `ai_agents_notes.txt` — AI Agents study notes.

## Project Release

**StudyBuddy v0.1** — Initial Streamlit application release.

Day 08 extends StudyBuddy with document loading and long-document summarisation.

### Document-Grounded Question Answering (RAG)

- Ask questions about your study documents.
- Semantic retrieval using ChromaDB.
- Context-grounded answers using Groq.
- Hugging Face sentence embeddings.
- Source references with PDF page numbers.
- Relevance filtering and fallback responses when answers are unavailable.

### AI Workflow Automation with n8n

- Built a visual AI research brief generator.
- Integrated Wikipedia through HTTP Request.
- Structured API responses using JSON expressions.
- Connected Groq GPT-OSS 120B through Basic LLM Chain.
- Generated three concise study points from article content.
- Exported the workflow for reuse.

Workflow: `n8n/day12-intro-workflow.json`

## Developer

Built as part of the 14 Days of AI Agents Challenge.

GitHub: https://github.com/AshrafS2623-Naik

---

*Built with curiosity and a passion for learning.*
