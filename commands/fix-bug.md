---
description: Fix a bug test-first, with a minimal change
argument-hint: <bug description or issue>
---

Bug to fix: $ARGUMENTS

Follow the CLAUDE.md principles:

1. **Reproduce**: find the cause and write a failing test that reproduces the bug. State your assumptions; if the report is ambiguous, ask before guessing.
2. **Fix**: make the smallest change that fixes the root cause. Do not refactor or reformat adjacent code.
3. **Verify**: run the new test and the existing related tests, and confirm they pass.
4. **Report**: root cause, files changed, and the test results (including any failures).
