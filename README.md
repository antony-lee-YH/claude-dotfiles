# Claude 個人設定

這個 repository 版控 Claude Code 的個人設定與自訂擴充，包括全域規則、斜線指令、hooks、rules 與 skills。

## 目錄結構

| 路徑 | 用途 |
| --- | --- |
| `CLAUDE.md` | 全域工程規則與工作流守則 |
| `settings.json` | Claude Code 設定，包括插件、模型、主題與 MCP 伺服器 |
| `commands/` | 自訂斜線指令 |
| `rules/` | 可依檔案路徑套用的額外規則 |
| `hooks/` | 工具執行前後使用的自動化 hook |
| `skills/` | 可重用的自訂技能 |

## 可用擴充

### 自訂指令

- `/commit`：檢查暫存變更並產生 commit message
- `/fix-bug`：以測試先行方式修復 bug
- `/pull-request`：測試、commit、push 並建立或提供 Pull Request
- `/review`：審查目前未提交的變更
- `/test-gen`：為指定檔案或函式產生測試

### Rules

- `api-guidelines.md`：套用於 API 與 route 相關程式碼
- `testing.md`：套用於測試檔案與測試目錄

### Hooks

- `hooks/check_secrets.py`：偵測準備 commit 的 staged diff 是否包含常見的金鑰或 token 格式

## 安裝與同步

1. 備份或先檢查現有的 `~/.claude` 設定。
2. Clone 或同步此 repository 至使用者目錄下的 `.claude`：

   ```powershell
   git clone <repository-url> "$env:USERPROFILE\.claude"
   ```

3. 重新啟動 Claude Code，使設定、rules、commands、hooks 與 skills 生效。

套用設定前，請確認任何路徑、MCP 伺服器與環境變數符合目前機器。

## 安全性

- 不要將 API keys、tokens、密碼或連線字串提交至 Git。
- `settings.json`、環境檔案與 MCP 設定若包含憑證，應改用本機環境變數或 secret manager。
- 提交前執行 `git diff --cached`；需要時也可執行 secret 掃描。
- `.gitignore` 預設忽略大部分執行時資料，只放行核心設定與自訂擴充。

## 維護原則

- 優先做必要且最小的修改，避免無關重構或格式變更。
- Bug 修復應先有可重現的失敗測試，再進行最小修正。
- 新功能至少涵蓋正常流程、邊界條件與無效輸入。
- Commit 使用 Conventional Commits，例如 `docs:`, `feat:`, `fix:` 或 `chore:`。
