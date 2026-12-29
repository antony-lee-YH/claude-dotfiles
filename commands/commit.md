---
description: Review staged changes and write a commit message
allowed-tools: Bash(git status:*), Bash(git diff:*), Bash(git log:*)
---

Current status: !`git status --short`
Staged changes: !`git diff --staged`
Recent commits (for style): !`git log --oneline -5`

Write a commit message for the staged changes:

1. Summarize *why* the change was made, not just what changed.
2. Subject line: imperative mood, 72 characters or fewer, matching the style of the recent commits.
3. Add a short body only if the reason is not obvious from the subject.
4. If the staged changes mix unrelated concerns, say so and suggest how to split them.
5. Check the staged diff for keys, connection strings or real env files, and warn me before committing if any appear.

Show me the message and wait for my approval before running `git commit`.
