---
name: agentic-workflow-development
description: Builds agentic workflows in Python with LangChain and LangGraph, using local Ollama models, a minimal FastAPI backend and buttons in a plain HTML page. Use when creating or changing an LLM workflow, agent or graph, or connecting one to a web page.
---

# Agentic workflow development

## Rules
- Use Python with LangChain and LangGraph, and FastAPI for a minimal backend.
- Use only models running locally in Ollama. No cloud models (including Ollama's own, such as `:cloud` names) or API keys.
- Run `ollama list` before choosing a model. Pass the name in `OLLAMA_MODEL`; do not hardcode it.
- If Ollama or a suitable model is missing, tell the user. Ask before downloading a model.
- Start with the smallest graph that works (one node). Add steps only when the task needs them.
- Validate any request input with Pydantic before it reaches the graph.
- These libraries change often. Check their current documentation before writing code.
- For anything about the page, follow the `frontend-development` skill.

## Run
Needs Python 3.11 or newer; check `python3 --version`. If it is older, replace `python3` below with a newer one (such as `python3.11`). If there is none, tell the user and ask before installing.

Put the backend in `main.py` and the page files in `static/`. From that folder (macOS or Linux):

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install fastapi uvicorn langgraph langchain-ollama
OLLAMA_MODEL=<installed-model> uvicorn main:app --reload
```

Then open http://127.0.0.1:8000. Tell the user these steps when you finish.

## Example: one button, one workflow
`main.py`:

```python
import logging
import os
from typing import TypedDict

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from langchain_ollama import ChatOllama
from langgraph.graph import END, START, StateGraph

llm = ChatOllama(model=os.environ["OLLAMA_MODEL"])

class State(TypedDict):
    greeting: str

def write_greeting(state: State):
    return {"greeting": llm.invoke("Write a one-sentence greeting.").content}

builder = StateGraph(State)
builder.add_node("write_greeting", write_greeting)
builder.add_edge(START, "write_greeting")
builder.add_edge("write_greeting", END)
graph = builder.compile()
app = FastAPI()

@app.post("/api/greeting")
def create_greeting():
    try:
        return graph.invoke({"greeting": ""})
    except Exception as error:
        logging.exception("Greeting workflow failed")
        raise HTTPException(502, "Workflow failed") from error

# Mounted last so it does not capture the API routes.
app.mount("/", StaticFiles(directory="static", html=True))
```

Inside `static/index.html`:

```html
<button id="run">Greet me</button>
<p id="output" role="status"></p>
<script src="script.js" defer></script>
```

`static/script.js`:

```javascript
const runButton = document.querySelector("#run");
const output = document.querySelector("#output");

runButton.addEventListener("click", async () => {
  runButton.disabled = true;
  output.textContent = "Working...";
  try {
    const response = await fetch("/api/greeting", { method: "POST" });
    if (!response.ok) throw new Error(`status ${response.status}`);
    output.textContent = (await response.json()).greeting;
  } catch (error) {
    output.textContent = `Could not get a greeting (${error.message}). Check the backend and Ollama.`;
  } finally {
    runButton.disabled = false;
  }
});
```
