
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

def get_llm(temperature=0.3):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env file")

    llm = ChatGroq(
       model="openai/gpt-oss-20b",
        temperature=temperature,
        max_tokens=1200
    )

    return llm
