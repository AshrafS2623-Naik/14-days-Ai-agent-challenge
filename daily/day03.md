
# Day 03 – Exploring Different LLM Providers

 // What I Learned

- Difference between open-weight and closed models.
- Local LLMs using Ollama vs cloud LLMs using Groq.
- How LangChain supports multiple LLM providers.
- How to switch models without changing the main application.

// Models Compared

| Model        | Provider | Average Response Time | Successful Responses |
|           ---|       ---|                   --- |                  --- |
| GPT-OSS 120B | Groq     |    1.10 sec           |        3/3           |
| GPT-OSS 20B  | Groq     |    1.24 sec           |        3/3           |
| Llama 3.2    | Ollama   |    28.31 sec          |        3/3           |

// Benchmark Observations

- GPT-OSS 120B was the fastest in my tests.
- GPT-OSS 20B delivered comparable response times.
- Llama 3.2 successfully generated all responses locally, but took longer on my laptop.
- Response quality and formatting varied depending on the prompt and model.

// Provider Switching Implementation

Updated `studybuddy/llm.py` to support:

- Groq using GPT-OSS 120B.
- Ollama using Llama 3.2.
- Provider selection through the `LLM_PROVIDER` environment variable.

Example:

`LLM_PROVIDER=groq`

or

`LLM_PROVIDER=ollama`

Both configurations were tested successfully using the same `main.py`.

// My Takeaway

I learned how to integrate multiple LLM providers into one application using LangChain. The ability to switch between cloud and local models through environment configuration makes StudyBuddy more flexible.

// Tools & Technologies

Python, LangChain, Groq, Ollama, GPT-OSS, Llama 3.2
