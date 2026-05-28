# Agentic Research Assistant

An **Agentic AI project** that demonstrates planning, tool use, memory, reflection, and final answer synthesis.

This project runs offline. It does not need paid API keys.

## What makes it agentic?

The assistant follows an agent loop:

1. Understand the user goal
2. Create a small plan
3. Select tools
4. Execute tools
5. Store observations in memory
6. Reflect on missing evidence
7. Produce a final answer with reasoning trail

## Built-in tools

- `knowledge_search`: searches local knowledge base
- `calculator`: solves safe math expressions
- `summarizer`: compresses long observations
- `memory`: stores intermediate facts

## Run

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python cli.py
```

Example queries:

```text
Explain how an agentic AI system is different from a normal chatbot.
Compare RAG and agentic AI in 3 points.
If model accuracy improves from 82 to 89, what is the absolute improvement?
```

## Run API

```bash
uvicorn api:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Tests

```bash
pytest -q
```
