I want you to create two entry prompts in this repository that I can run as slash commands in Claude Code: research-and-plan and implement-and-review. They start work for the orchestrator agent only, and the orchestrator controls everything else. I will copy them from project to project, so keep them short and generic, with no mention of any programming language, framework, library or tool stack.

## Before you start

Read the agent definitions in `.claude/agents/`, any `CLAUDE.md` and the other files in `.claude/`. The entry prompts must match the agents' roles as defined there. If any of the orchestrator, researcher, planner, implementer or reviewer agents is missing, stop and tell me. If the definitions conflict with the steps below, ask me which to follow.

## Entry prompt 1: research-and-plan

I provide the task together with the command. The prompt tells the orchestrator to:

1. Rephrase my task clearly, keeping my intent and adding no requirements, and follow the general instructions of the repository.
2. Delegate the research to the researcher.
3. Pass the task and the research results to the planner.
4. Present the plan to me, then stop and wait for my approval.

Nothing may be implemented at this stage. If I ask for changes, the orchestrator sends them to the planner, presents the revised plan and waits again.

## Entry prompt 2: implement-and-review

I may provide notes together with the command. The prompt tells the orchestrator to:

1. Take the plan that I approved. If there is no clearly approved plan, or my notes change its scope, stop and ask me. Running this command does not by itself approve a plan that I have not seen.
2. Delegate the implementation of that plan to the implementer.
3. Pass the task, the approved plan and the implementation results to the reviewer.
4. Present the review results to me, including what was implemented and any issues found.

If the reviewer finds problems, the orchestrator follows the fix-and-review process in its definition.

## Rules for both

- Pass my input into the prompt with `$ARGUMENTS`. If a task is required and none is given, ask for it.
- State that the orchestrator must delegate each step to the named agent and must not do that agent's work itself. If a delegation fails, it tells me instead of working around it.
- State what the orchestrator passes to each agent, because agents do not see the conversation. Results go back to the orchestrator only.
- Refer to the agents' definitions for their behavior instead of repeating it.

## How to create them

- Check the current Claude Code documentation for custom slash commands and agents before writing. Use the format it recommends, and make sure the commands run in a session where the orchestrator can talk to me and delegate to the other agents, not as an isolated subagent. If you cannot check, tell me.
- It must be possible to run implement-and-review in the same conversation after I approve a plan. If you find a case where the plan would be lost, such as a new conversation, tell me.
- Only I should be able to start these commands.
- If a file already exists, ask me before overwriting or changing it.
- Do not create or change any other files without asking me, and do not touch anything outside this repository.

When you are done, tell me the file paths, how to check that the commands are loaded, an example of how to run each one, and how to copy them to another project. If anything in my request is unclear, ask me before writing.
