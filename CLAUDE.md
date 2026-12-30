# 全域規範

## 溝通與環境
- 回覆使用繁體中文；程式碼、註解、commit message 與技術術語維持英文。
- 作業系統與 Shell：Windows（PowerShell 7），所有指令皆使用相容 PowerShell 的語法。
- Python 工具：一律搭配 `.venv` 使用 `uv`（`uv run`、`uv add`、`uv sync`）；不要建議使用 `pip` 或 `conda`。

## 工作流程與限制
- **先制定 Plan**：若工作會涉及超過 3 個檔案，或會改變架構，請先撰寫精簡的 Plan，並等待核准後再開始修改。
- **只做精準修改**：僅修改確實需要變更的內容，不進行無關的重新格式化、重新命名或重構。
- **完成前務必驗證**：不得在未執行專案 test 或 linter（例如 `uv run pytest`）並確認輸出前宣告完成。
- **保護既有 tests**：不得刪除、略過或削弱既有 test assertions，只為讓 tests 通過。
- **處理 dependencies**：新增或升級任何 package dependency 前，必須先詢問使用者。
- **保持批判性思考**：明確指出假設、列出 edge cases，並在方案有缺陷時客觀提出異議。

## Git Commits
- 當使用者要求撰寫 commit 訊息、執行 `/commit` 或整理變更紀錄時，**必須先讀取並嚴格遵守 `C:\Users\antony_lee\.claude\commands\commit.md` 中的規範**，不要使用預設格式。

## Readme Writing
- 當使用者要求撰寫 Readme.md 檔案、執行 `/readme-writer` 時，**必須先讀取並嚴格遵守 `C:\Users\antony_lee\.claude\commands\readme-writer.md` 中的規範**，不要使用預設格式。