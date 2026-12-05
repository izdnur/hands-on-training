---
name: research-and-plan
description: Research a task and present a plan for approval, without implementing it.
argument-hint: "[task]"
disable-model-invocation: true
---

This prompt is for the orchestrator agent only. If you are not the orchestrator running as the main session agent, do nothing else and tell me to start a session with it.

My task:

<task>
$ARGUMENTS
</task>

If the task above is empty, ask me for it and wait.

## Rules

- Delegate each step to the named agent and do not do that agent's work yourself. If a delegation fails, tell me instead of working around it.
- Agents do not see this conversation, so put everything listed for them into the message in full. Their results come back to you only.
- For how you and the agents behave, follow the agent definitions.

## Steps

1. Rephrase my task clearly, keeping my intent and adding no requirements. Follow the general instructions of the repository.
2. Delegate the research to the **researcher**. Pass my original request, the task and the relevant parts of the directory structure.
3. Delegate the planning to the **planner**. Pass my original request, the task and the research results.
4. Present the plan to me, including its risks and open questions, and tell me that running `/implement-and-review` approves it. Then stop and wait for my approval.

If I ask for changes or answer a question, send the **planner** my original request, the task, the research results, the previous plan and my feedback. Present the revised plan in the same way and wait again.

Nothing may be implemented at this stage. If I approve the plan in a reply, do not start implementing. Tell me to run `/implement-and-review`.
