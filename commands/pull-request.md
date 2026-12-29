---
description: 測試、commit、推送並建立 Pull Request
argument-hint: [PR 重點或目標分支]
allowed-tools: Bash(git status:*), Bash(git diff:*), Bash(git log:*), Bash(git branch:*)
---

目前分支：!`git branch --show-current`
目前狀態：!`git status --short`
近期 commit（參考風格）：!`git log --oneline -5`

補充說明（可能為空）：$ARGUMENTS

請依序執行 Pull Request 工作流。任何一步失敗請立刻停止並向我回報，不要跳過步驟或繞過檢查（包含 hook，禁止 `--no-verify`、force push）。

1. **檢查變更**
   - 重新執行 `git status`，並用 `git diff HEAD` 檢視修改；未追蹤的檔案不在 diff 裡，要另外讀內容。
   - 目標分支預設為遠端的預設分支，除非補充說明另有指定。
   - 若沒有未提交的變更，也沒有領先目標分支的 commit，回報後結束。
   - 若變更混雜不相關的事項，先列出分組並問我要納入哪些。
   - 若在 `main` 或 `master`，依修改內容建立並切換到新分支（`feat/xxx`、`fix/xxx`、`docs/xxx` 等）。若主分支已有未推送的 commit，先告訴我。

2. **測試**
   - 依專案實際設定決定測試指令（例如 `pytest`、`npm test`），執行並記錄結果。
   - 測試失敗：停止並分析原因，不要 commit。
   - 專案沒有任何測試（例如只改文件或設定）：不算失敗，但在回報與 PR 內容寫明「未執行測試」及原因。

3. **Commit 與推送**
   - 逐一指定檔案 `git add <檔案>`，不要用 `git add .` 或 `git add -A`。
   - 確認 `env/` 與 `.env*` 沒有被追蹤或暫存，且存在的這類檔案已被忽略（`git check-ignore`）。
   - 掃描 `git diff --staged`，不得含金鑰、連線字串或 token；發現就停止，且不要把值印出來。
   - 依暫存內容寫 Conventional Commits 訊息，說明修改原因，風格比照近期 commit。
   - 執行 `git commit`，再執行 `git push -u origin HEAD`。

4. **建立 Pull Request**
   - PR 標題與內容依目標分支到 HEAD 的**所有** commit 撰寫，內容包含「修改動機」、「主要變更」、「測試結果」。
   - 有 `gh` 且已登入：先用 `gh pr view` 確認此分支是否已有開啟中的 PR；有就回傳網址，沒有才執行 `gh pr create --base <目標分支> --title "..." --body-file <暫存檔>`（暫存檔放在 repo 之外）。
   - 沒有 `gh` 或未登入：不要自行安裝或登入。給我建立 PR 的網址（`<repo 網址>/compare/<目標分支>...<分支>?expand=1`）與可直接貼上的標題、內容，並說明 PR 尚未建立。

5. **回報**：分支名稱、commit、測試結果、PR 網址，以及任何未驗證的項目。
