I want you to create two Claude Code skills in this repository: one for frontend development and one for agentic workflow development. I will copy them from project to project, so they must not depend on anything specific to this one. Keep both as simple and basic as possible.

## Skill 1: frontend-development

- Use plain HTML, CSS and JavaScript only, with no frameworks, libraries or build step.
- Make pages look beautiful with proper CSS: clean layout, consistent spacing and colors, readable text, and a design that works on small and large screens.
- Keep HTML, CSS and JavaScript in separate files.
- Show clear loading and error states for actions that take time.

## Skill 2: agentic-workflow-development

- Use Python with LangChain and LangGraph.
- Connect to LLM models running locally in Ollama. Do not use cloud models or API keys.
- Do not hardcode a model name without checking which models are installed.
- Let buttons in a plain HTML frontend run the workflows, through a minimal Python backend built with FastAPI.
- Start from the smallest working graph and add steps only when the task needs them.
- Explain how to start the backend and open the frontend.

## How to write the skills

- Save them to `.claude/skills/frontend-development/SKILL.md` and `.claude/skills/agentic-workflow-development/SKILL.md`.
- Start each file with YAML frontmatter containing `name` and `description`. The description must say what the skill does and when to use it, because Claude relies on it to decide when to load the skill.
- Keep each file short and in plain language, under 100 lines.
- Include at most one minimal example in each, only where it makes the instructions clearer. The agentic example should show one button calling one workflow.
- LangChain and LangGraph change often, so check their current documentation before writing any code in the skill. If you cannot check, tell me.
- The two skills should work together without repeating each other. The agentic skill should rely on the frontend skill for anything about the page.
- Read any existing `CLAUDE.md` and files in `.claude/` first. Do not repeat or contradict them, and tell me about any conflict.
- If a skill already exists, ask me before overwriting or changing it.
- Do not create or change any other files, install packages, or touch anything outside this repository.

When you are done, tell me the file paths, how to check that the skills are loaded, an example request that would use each one, and how to copy them to another project. If anything in my request is unclear, ask me before writing.
