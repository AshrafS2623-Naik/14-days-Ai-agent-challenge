
from studybuddy.chains import study_chain


topics = [
    {
        "level": "college",
        "topic": "Tokens in Large Language Models (LLMs)"
    },
    {
        "level": "college",
        "topic": "Temperature parameter in LLM text generation"
    },
    {
        "level": "college",
        "topic": "Context Window in Large Language Models (LLMs)"
    },
]

results = study_chain.batch(topics)

for topic, result in zip(topics, results):
    print(f"\n===== {topic['topic'].upper()} =====\n")
    print(result)
    print("\n" + "-" * 50)
