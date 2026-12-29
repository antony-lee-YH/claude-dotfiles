---
description: Generate tests for a file or function
argument-hint: <file or function>
---

Write tests for: $ARGUMENTS

Follow `.claude/rules/testing.md`:

1. Read the target and the existing tests first; match the project's test framework, naming and style.
2. Cover the happy path, edge cases (empty, boundary, null) and invalid input.
3. Keep tests deterministic: no real network, no dependence on time or ordering.
4. Test behavior, not implementation details; one concern per test with a clear name.
5. Run the tests and report the results, including any failures. Do not change production code unless I ask.
