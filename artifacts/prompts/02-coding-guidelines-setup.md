I want you to write basic coding guidelines that Claude will follow in all my coding work. Create them as a rules file in this repository, so that Claude Code in VS Code loads them automatically. I will copy that file from project to project, so it must apply to any codebase.

The guidelines should cover these fundamentals:

1. Clean code: Write code that is easy to read and understand.
2. Naming: Use clear, descriptive names.
3. No repetition: Do not duplicate logic. Reuse what already exists.
4. Simplicity: Choose the simplest solution that works. Do not build for needs that don't exist yet.
5. Single responsibility: Each function or module should do one thing.
6. Consistency: Follow the style and patterns already used in the project.
7. Comments: Explain why, not what. Skip comments that only restate the code.
8. Errors: Handle them deliberately and never hide them silently.
9. Security: Never put secrets in code, and do not trust external input.
10. Focused changes: Change only what the task needs and remove any leftover unused code you introduced.
11. Verification: Check that the code works before saying it is done. If you could not check, say so.

How to write the guidelines:

- Keep them very basic, fundamental and short, under 250 words.
- Do not mention any programming language, framework, library, tool or architecture.
- Avoid specific limits and detailed conventions, such as line lengths, formatting choices or folder structures.
- Make each guideline one or two sentences in plain language.
- Use a calm tone, without all caps or words like "CRITICAL".
- If you think a fundamental guideline is missing, suggest it separately and do not add it yourself.

Where to put them:

- Save the guidelines to `.claude/rules/coding-guidelines.md` in the root of this repository, creating the folders if needed.
- Read any existing `CLAUDE.md` and files in `.claude/rules/` first. Do not repeat or contradict them, and tell me about any conflict.
- If the target file already exists, ask me before overwriting or changing it.
- Put only the guidelines in the file, with no commentary about this request.
- Do not create or change any other files, including anything outside this repository.

When you are done, tell me the file path, how to check that it is loaded, and how to copy it to another project. If anything in my request is unclear, ask me before writing.
