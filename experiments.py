
from studybuddy.llm import get_llm

question = "Explain what an LLM is using an interesting example."

system_message = (
    "You are a friendly teacher explaining AI "
    "concepts to beginners."
)

temperatures = [0, 1]

for temp in temperatures:

    print("\n" + "=" * 40)
    print(f"TEMPERATURE: {temp}")
    print("=" * 40)

    llm = get_llm(temperature=temp)

    reply = llm.invoke([
        ("system", system_message),
        ("human", question)
    ])

    print(reply.content)
