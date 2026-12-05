---
name: implement-and-review
description: Implement the approved plan and have the result reviewed.
argument-hint: "[notes]"
disable-model-invocation: true
---

This prompt is for the orchestrator agent only. If you are not the orchestrator running as the main session agent, do nothing else and tell me to start a session with it.

My notes (may be empty):

<notes>
$ARGUMENTS
</notes>

## Rules

- Delegate each step to the named agent and do not do that agent's work yourself. If a delegation fails, tell me instead of working around it.
- Agents do not see this conversation, so put everything listed for them into the message in full. Their results come back to you only.
- For how you and the agents behave, follow the agent definitions.

## Steps

1. Take the latest plan in this conversation. Running this command approves it only if you have already shown it to me and I have not rejected it or asked for changes since. It never approves a plan I have not seen. Stop and ask me if there is no plan approved in this way, if a question in it is still unanswered both in the conversation and in my notes, if my notes change its scope, or if the full text of the task or plan is no longer available. Notes within the plan's scope are conditions of the plan, so include them whenever you pass it on.
2. Delegate the implementation to the **implementer**. Pass the task and the approved plan, including any conditions I set.
3. Delegate the review to the **reviewer**. Pass the task, the approved plan and the implementation results.
4. If the reviewer finds problems, follow the fix-and-review process in your definition, including what it passes to each agent.
5. Present the review results to me, including what was implemented and any issues found.
