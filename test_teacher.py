
from studybuddy.llm import get_llm

llm = get_llm(temperature=0.3)

reply = llm.invoke([
    (
        "system",
        "You are a patient teacher. Explain technical "
        "concepts in simple language with beginner examples."
    ),
    (
        "human",
        "Explain what an LLM is and how it works."
    )
])

print("TEACHER RESPONSE:")
print(reply.content)
print("\nResponse metadata:")
print(reply.response_metadata)
