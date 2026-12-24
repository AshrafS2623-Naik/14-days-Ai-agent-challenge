
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm(temperature=0.3):
    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY not found in .env file")

        return ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=temperature,
            max_tokens=2000,
        )

    elif provider == "ollama":
        return ChatOllama(
            model="llama3.2",
            temperature=temperature,
            num_predict=1200,
        )

    else:
        raise ValueError(
            "Unsupported LLM_PROVIDER. Choose 'groq' or 'ollama'."
        )
