---
description: Generate a Traditional Chinese commit message focused on why and modified files
allowed-tools: Bash(git status:*), Bash(git diff:*), Bash(git log:*)
---

目前狀態：!`git status --short`
近期 commit（參考風格）：!`git log --oneline -5`
暫存變更：!`git diff --cached`

請依照以下規則為上述暫存變更產生 commit 訊息：

1. 使用繁體中文；Conventional Commit 類型、技術術語、檔案路徑與 code identifier 保持英文。
2. 標題使用 `feat:`, `fix:`, `refactor:`, `docs:` 或 `chore:`，祈使語氣，最多 50 字元。
3. 以修改動機為主，説明要解決的問題、痛點或達成的技術目標，不逐行重述 diff。
4. 在內文列出所有新增、修改或刪除的檔案。
5. 若暫存變更包含不相關的事項，明確指出並建議拆成不同 commits，不自行合併或規避。
6. 檢查暫存 diff 是否包含金鑰、連線字串、real env file 或其他 secret；發現時不要重現敏感值，且停止產生可提交版本。
7. 結尾加入：
   `Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>`

輸出格式：

```text
<類型>: <一句話說明修改目的>

## 修改動機
- <說明解決的問題或達成的目標>

## 改動檔案
- `path/to/file`

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>
```

只呈現草稿並等待使用者確認，不執行 `git commit`。