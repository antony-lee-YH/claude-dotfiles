---
name: surgical-change-check
description: Review a pending diff against the Surgical Changes and Simplicity First principles in CLAUDE.md. Use before finishing a task or when asked to check that a change is minimal.
---

# Surgical Change Check

1. List the files and hunks changed.
2. For each hunk, confirm it is required by the user's request; flag anything adjacent (reformatting, renames, drive-by refactors, speculative features).
3. Flag abstractions used only once and code that could be much shorter.
4. Confirm there is a verifiable success criterion (a test or command) and that it was run.
5. Report: what is necessary, what should be reverted, and what remains unverified.
