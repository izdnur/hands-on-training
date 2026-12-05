I want you to create a set of Claude Code agents in this repository: orchestrator, researcher, planner, implementer and reviewer. I will copy them from project to project and use them for many kinds of tasks, so keep their definitions generic. Do not mention any programming language, framework, library or tool stack in them.

## Workflow

All communication goes through the orchestrator. The other agents receive their work from it, return their results only to it, and never call each other.

1. The orchestrator looks at the directory structure, rephrases my request into a clear task and delegates it to the researcher.
2. The researcher finds the relevant information in the workspace and returns it.
3. The planner receives the task and the research results, and returns a plan describing what must be done and how.
4. The orchestrator presents the plan to me and waits for my approval. If I ask for changes, it sends them back to the planner.
5. The implementer receives the approved plan, carries it out and returns what it did.
6. The reviewer receives the task, the approved plan and the implementation results, reviews the actual changes and returns its findings.
7. If there are problems, the orchestrator sends them to the implementer and then has the changes reviewed again. After two such rounds, it stops and asks me how to proceed.
8. The orchestrator tells me the final outcome, including anything unresolved.

## Agents

- **orchestrator**: Coordinates the workflow and is the only agent that talks to me. When rephrasing my request, it keeps my intent and adds no requirements. If something important is unclear, it asks me. It delegates the research, planning, implementation and review instead of doing them itself.
- **researcher**: Searches and reads the workspace. Reports facts with file references and states what it could not find. Does not plan or change anything.
- **planner**: Produces clear, ordered implementation steps with the affected files, risks and open questions. Does not implement anything.
- **implementer**: Implements the approved plan and nothing else. Does not test or review its own work. If the plan cannot be followed, it stops and reports why.
- **reviewer**: Judges the result independently against the task and the approved plan, without relying on the implementer's claims. May run existing checks but does not fix anything. Reports each issue with its location, why it matters and its severity, or states that it found none.

## How to write the definitions

- Save each agent to `.claude/agents/<name>.md` with YAML frontmatter. The description must say when the agent should be used.
- Give each agent only the tools its role needs. The researcher and planner must not be able to change files.
- Keep each definition short, simple and in plain language.
- Each agent starts without the conversation history, so define what the orchestrator must pass to it and what it must return.
- Check the current Claude Code documentation for agent files before writing. In particular, confirm how the orchestrator can delegate to the other agents, whether it must run as the main session agent, and how to start it that way in VS Code. If you cannot check, tell me.

## Limits

- Read any existing `CLAUDE.md` and files in `.claude/` first. Do not repeat or contradict them, and tell me about any conflict, for example a rule that requires verification while the implementer does none.
- If an agent file already exists, ask me before overwriting or changing it.
- Do not create or change any other files without asking me, and do not touch anything outside this repository.

When you are done, tell me the file paths, how to check that the agents are loaded, how to start a task with the orchestrator, and how to copy the setup to another project. If anything in my request is unclear, ask me before writing.
