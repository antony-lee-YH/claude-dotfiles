---
paths:
  - "**/*.test.*"
  - "**/*.spec.*"
  - "tests/**"
---

# Testing Rules

- Bug fix: write a failing test that reproduces it first, then make it pass.
- New behavior needs tests for the happy path, edge cases and invalid input.
- Tests must be deterministic: no real network, no reliance on time or ordering.
- Test behavior, not implementation details; one concern per test, clear names.
- Run the relevant tests before declaring a task done, and report failures honestly.
