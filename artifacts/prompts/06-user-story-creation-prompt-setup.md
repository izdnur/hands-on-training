I want you to create a reusable prompt in this repository that turns the transcript of a recording into user stories, following user story best practices. I will run it as a slash command in Claude Code and provide the transcript with it. I will copy it from project to project, so keep it generic, short and simple, with no mention of any programming language, framework, library or tool stack.

## What the user story prompt must do

- Start the orchestrator, which controls the work. Accept the transcript as pasted text or a file path through `$ARGUMENTS`. If none is given, ask for it.
- Use only what is in the transcript. Do not invent features, roles or requirements. List anything unclear or contradictory as open questions.
- Write stories about business-level features: what a user needs and why it is valuable. Leave out technical tasks and implementation details.
- Follow the INVEST principles: independent, negotiable, valuable, estimable, small and testable.
- Use this structure for each story: a short title, "As a <role>, I want <goal>, so that <benefit>", a few testable acceptance criteria, and open questions if there are any.
- Keep each story short enough to read in under a minute. Split a story that covers more than one feature.
- Combine repeated mentions of the same need, and ignore small talk and off-topic discussion.
- Show me the proposed list of stories and wait for my approval before creating any files.
- After approval, save each story as a separate file under `/docs/stories` in the root directory of this workspace (a folder inside the workspace, not at the root of the computer). Use numbered, descriptive file names such as `001-short-title.md`.
- Do not overwrite existing stories. Continue the numbering, and tell me about duplicates or conflicts.

## Examples to include in it

Include a few short good and bad examples, each bad one with the reason it is bad and how to fix it. Cover at least these problems: a technical task written as a story, a story that is too big, a missing or empty benefit, and acceptance criteria that cannot be tested. Use everyday business examples that do not depend on a particular industry, and make clear that they must never be copied into real output.

## How to create it

- Read the agent definitions in `.claude/agents/`, any `CLAUDE.md` and the other files in `.claude/` first. Use the existing agents through the orchestrator according to their definitions. If the agents are missing or the steps above conflict with their definitions, stop and tell me.
- Check the current Claude Code documentation for custom slash commands before writing, and make sure the command runs where the orchestrator can talk to me and delegate. If you cannot check, tell me.
- If the file already exists, ask me before overwriting or changing it.
- Create only the prompt now. Do not create any user stories, change other files or touch anything outside this repository.

When you are done, tell me the file path, how to run it with a transcript, and how to copy it to another project. If anything in my request is unclear, ask me before writing.
