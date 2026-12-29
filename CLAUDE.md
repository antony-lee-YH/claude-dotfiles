# Global Engineering Rules

## Communication & Environment
- Reply in Traditional Chinese (繁體中文); keep code, comments, commit messages, and technical terms in English.
- OS & Shell: Windows (PowerShell 7). Always use PowerShell-compatible commands.
- Python Tooling: Always use `uv` with `.venv` (`uv run`, `uv add`, `uv sync`). Never suggest `pip` or `conda`.

## Workflow & Guardrails
- **Plan First**: If a task touches more than 3 files or changes architecture, write a concise plan and wait for approval before editing.
- **Surgical Changes Only**: Modify only the lines strictly required. Never reformat, rename, or refactor unrelated code.
- **Verify Before Done**: Never claim a task is complete without running the project's tests/linter (e.g., `uv run pytest`) and showing the output.
- **Protect Tests**: Never delete, skip, or weaken existing test assertions just to make tests pass.
- **Dependencies**: Always ask before adding or upgrading any package dependency.
- **Critical Thinking**: Surface assumptions explicitly, point out edge cases, and push back objectively if a requested approach is flawed.

## Git Commits
- Use Conventional Commits (`feat:`, `fix:`, `refactor:`, `docs:`, `chore:`) in imperative mood, max 50 chars for the subject line.
