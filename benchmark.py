
import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

prompts = [
    "Explain generative AI in 100 words using one simple example.",
    "Explain the difference between AI, ML and DL in exactly 5 bullet points.",
    "Create a practical 7-day study plan for 5 subjects. Use a concise table."
]

models = {
    "Groq GPT-OSS 120B": ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.2,
        max_tokens=1200
    ),
    "Groq GPT-OSS 20B": ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.2,
        max_tokens=2000
    ),
    "Ollama Llama 3.2": ChatOllama(
        model="llama3.2",
        temperature=0.2,
        num_predict=1200
    )
}

results = []

for model_name, model in models.items():

    print("\n" + "=" * 65)
    print(f"MODEL: {model_name}")
    print("=" * 65)

    for i, prompt in enumerate(prompts, start=1):

        print(f"\nPROMPT {i}: {prompt}")

        try:
            start = time.perf_counter()
            response = model.invoke(prompt)
            elapsed = time.perf_counter() - start

            answer = response.content
            print("Finish reason:", response.response_metadata.get("finish_reason"))
            print("Token usage:", response.response_metadata.get("token_usage"))
            print("Additional info:", response.additional_kwargs)

            print("\nANSWER:")
            print(answer if answer else "[EMPTY RESPONSE]")

            print(f"\nTIME: {elapsed:.2f} seconds")

            results.append({
                "model": model_name,
                "prompt": i,
                "time": elapsed,
                "success": bool(answer.strip())
            })

        except Exception as error:
            print("\nERROR:", error)

            results.append({
                "model": model_name,
                "prompt": i,
                "time": None,
                "success": False
            })

print("\n\nFINAL BENCHMARK SUMMARY")
print("=" * 65)

for result in results:
    print(result)

