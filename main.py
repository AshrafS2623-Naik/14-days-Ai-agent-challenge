
from studybuddy.llm import get_llm

llm = get_llm(temperature=0.3)

reply = llm.invoke([
    ("system", "You are a patient teacher for absolute beginners."),
    ("human", "Explain what an LLM is in 3 short lines."),
])

print(reply.content)
