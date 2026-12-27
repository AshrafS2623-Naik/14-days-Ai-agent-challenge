# Day 06 - Conversation History & Memory

// What I Learned

- LLMs are stateless by default.
- Chat history helps maintain conversation context.
- Previous messages must be sent with every request.
- Longer histories consume more tokens.
- Trimming controls conversation history.
- System messages define the AI's personality and behaviour.

// Implementation

Created a terminal-based AI chatbot using:
- LangChain
- SystemMessage
- HumanMessage
- AIMessage (returned by the model)
- ChatGroq / ChatOllama

Created:
- studybuddy/chat.py
- chat_app.py

// Experiment 1: 10-message history ( max_messages = 10)

StudyBuddy remembered my name and recent
conversation details.

// Experiment 2: 4-message history( max_messages = 4)

StudyBuddy forgot my original introduction
and exam date because older messages were
removed during trimming.

It still remembered recent discussion topics.

// Key Takeaway

LLMs do not automatically remember previous
conversations. Applications maintain context
by storing and resending conversation history.

Trimming helps manage token usage and context
window limitations, but it can remove important
information