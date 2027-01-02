
# Day 12 – Introduction to n8n and Workflow Automation

## 1. What I Learned

explored n8n, a visual workflow automation platform.

Instead of writing every step in Python, n8n allows us to connect nodes and automate tasks through a visual workflow.

Key concepts:
- Node-based workflow automation.
- Triggers vs action nodes.
- JSON data items flowing between nodes.
- Expressions for accessing data from previous nodes.
- Secure credential management.
- Connecting LLMs to automation workflows.

## 2. Project: StudyBuddy AI Research Brief Generator

Built my first AI-powered workflow using n8n Cloud.

The workflow fetches information from Wikipedia, processes the response and generates three study points using Groq.

### Workflow Architecture

Manual Trigger
    ↓
HTTP Request
    ↓
Edit Fields
    ↓
Basic LLM Chain
    ↓
Groq Chat Model (connected sub-node)

## 3. Node-by-Node Implementation

### Node 1: Manual Trigger – Launch Research

Starts the workflow when manually executed.

### Node 2: HTTP Request – Fetch Knowledge

- Method: GET
- API: Wikipedia REST API
- Topic: Transformer (deep learning)
- Added User-Agent and Accept headers.
- Retrieved the article title and extract.

### Node 3: Edit Fields – Structure Context

Used JSON expressions to extract the required information.

| Field | Value |
|---|---|
| topic | `{{ $json.title }}` |
| source | Wikipedia |
| summary | `{{ $json.extract }}` |

This transformed the API response into three clean fields.

### Node 4: Basic LLM Chain – Generate Study Notes

Connected a Groq Chat Model using my Groq credential.

- Model: `openai/gpt-oss-120b`
- Prompt: StudyBuddy Research Brief Prompt.
- Output: Exactly three student-friendly bullet points.
- Instructions: Use the supplied article and avoid unsupported information.

## 4. Understanding JSON and Expressions

Every node passes data to the next node as JSON items.

Expressions allow us to access data dynamically.

Examples:

- `{{ $json.title }}` – retrieves the article title.
- `{{ $json.extract }}` – retrieves the article summary.
- `{{ $json.source }}` – retrieves the source name.

This makes workflows dynamic instead of relying on hardcoded values.

## 5. Credentials and Security

Connected my Groq account through n8n's credential manager.

The API key is stored as a credential rather than being written directly into the workflow prompt.

The exported workflow references the saved credential without including its API key.

## 6. Final Execution Result

Successfully executed the complete four-node workflow.

Generated three study points covering:

1. Tokenisation and Embeddings.
2. Multi-Head Attention.
3. Positional Information.

Source: Wikipedia – Transformer (deep learning).

The workflow returned a successful execution with all main nodes completing.

## 7. Python vs Visual Automation

In Python, I build prompt chains by writing code and connecting components programmatically.

In n8n, I can create a similar pipeline visually by connecting nodes and configuring their inputs and outputs.

Both approaches can automate AI workflows, but n8n makes the flow easier to inspect visually.

## 8. Files Created

- `n8n/day12-intro-workflow.json`
- `daily/day12.md`
- `assets/Day12-workflow.png`

## 9. Key Takeaways

- n8n makes workflow automation visual and modular.
- Triggers control when workflows start.
- Nodes process and pass JSON data.
- Expressions connect information between nodes.
- LLMs can be integrated into automation workflows.
- Credentials should always be stored securely.

## 10. Day 12 Status

Completed the n8n introduction challenge, built and executed an AI-powered research brief workflow, connected Groq, and exported the workflow for GitHub.
