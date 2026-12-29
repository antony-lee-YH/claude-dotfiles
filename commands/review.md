---
description: Review the current uncommitted changes
argument-hint: [file or area to focus on]
allowed-tools: Bash(git status:*), Bash(git diff:*)
---

Changes: !`git diff HEAD`

Review these changes. Focus: $ARGUMENTS

Check for:

- **Correctness**: bugs, unhandled edge cases, wrong assumptions.
- **Security**: input validation, secrets, injection, unsafe permissions.
- **Scope**: edits not required by the task (drive-by refactors, formatting, speculative features).
- **Tests**: missing or weak coverage for the new behavior.

Report findings ordered by severity, each with file and line and a concrete fix. If you find nothing, say so plainly. Do not modify any files.
