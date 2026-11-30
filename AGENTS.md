# LoopFlow R2M Repository Instructions

範圍：本 repo。另須遵守上一層 `E:\_GitHub\AGENTS.md`。

## 開始作業前必讀

AI 必須依序完整讀取：

1. `wip/docs/實作總覽.md`
2. `wip/docs/資料契約.md`
3. `wip/docs/工作流程.md`
4. `wip/docs/開發任務與路徑.md`
5. `wip/docs/系統設定.md`
6. `wip/docs/重構進度.md`

契約細節未盤完或需追溯決策時另讀：`wip/docs/前期規劃/資料生態決策表.md`（寬版閱讀用 `資料生態決策表.html`）、`wip/docs/rhino指令.md`。`前期規劃/` 其餘檔是原則／過程，不是日常實作規格；與六份實作文件衝突時以六份為準。

公開的 `README*.md`、`docs/USER_GUIDE*.md` 與 `docs/COMMANDS*.md` 是使用者入口（繁中為準），不是實作權威。重構中的文件、原始碼、fixtures 與測試統一放在 `wip/`。Dropbox 工作檔路徑依上一層 `工作檔路徑.md` 解析，不得寫死單一電腦的絕對路徑。

## 產品定位

獨立產品：**Rhino 發布建築殼 IFC ↔ Revit／Archicad 用 IFC 作業（BIM 幾何 IFC 回 Rhino 當 Worksession 外參）**。不是 LoopFlow 2.0 出圖、不是 R2B、不是 R2O。沒有 3D BIM 對口就不做。BIM 端不寫外掛。

跨產品順序：R2B／R2O 主鏈已發布；本產品 IfcOpenShell **Rhino 端針刺已過、實作前規格已補齊**，C01 核心已開工。家中 Archicad 已能匯入針刺測檔；Revit Link IFC 已過。**Archicad 只有家中電腦。** 公司日只做 Rhino／單元測試。功能碼須兩端能測再寫（Models 的消費＝BIM 能連結；連結驗收放家中）。

**C01 的 ED-07、ED-13、ED-29 已採用。** `RMModels`／`RMInbound`／`RMOpen` 已寫。B03 牆 inbound 已過；不再測真實風管／水管。

決策表 16 列待決已於 2026-09-21 採用（三欄字母全數一致，非盲填；使用者授權兩家以上相同即採用）。HTML 由 `wip/tools/fill_decision_table.py` 產生，不要手動編輯。改口先改已決列與契約，再 `--html-only` 重產 HTML。

## 分支與版本

- `main` 與 `v1-development` 對齊。現行公開 yak `loopflow-rhino-to-mep-sync` **1.1.3**。Rhino 8 與 Rhino 9 裝同一份 `rh8_0`，不發 `rh9_0`。`v1.0.0`、`v1.0.1`、`v1.0.2`、`v1.0.3`、`v1.0.4`、`v1.0.5`、`v1.1.0`、`v1.1.1` 與 `v1.1.2` 永不移動或覆寫。指令名／磁碟檔名已凍（`RMOpen`／`RMStorey`／`RMModels`／`RMInbound`；`R2M.ifc`／`config.json`）。工具列清單與外掛勾選名是 **LoopFlow R2M**。按鈕名稱帶 **R2M** 前綴。
- 每批從 `v1-development` 開 `codex/v1-<scope>`，合入後再依授權合入 `main`；不要把 R2M 合進 LoopFlow／R2B／R2O 的整合分支。
- 日後 tag／Release 永不移動或覆寫。

## 文件與語言

- 維護、架構、設定與進度文件一律使用繁體中文。
- 對外英文 README 是發布翻譯；功能事實改變時必須與繁中同步。
- 模組完整責任、流程、schema、副作用寫入 `wip/docs/` 六份實作文件。
- 新增或修改的 docstring、區塊註解與行內註解使用繁體中文；API、識別字、Rhino／IFC／第三方授權文字維持原文。

## AI 作業流程

**開發節奏：能做就做、需確認再停。** 在已決契約與 `開發任務與路徑.md` 範圍內直接推進文件與可自動驗證的實作；僅在改已決 ED、凍結使用者可見名稱／檔名、破壞性操作、本機正式 runtime 安裝、或明顯契約衝突時停下來問使用者。

1. 確認 repo、branch、origin 與乾淨工作樹；只用 fast-forward pull。
2. 讀取上述六份文件，從 `重構進度.md` 確認目前階段與限制。
3. 一批只處理一個範圍。
4. 本階段已開始寫 `wip/src/`；一批一個範圍。不需 Rhino 的測試必須先綠（在 `wip/` 跑）。
5. 同步更新六份實作文件中受影響者；公開使用說明若行為改變也要改。
6. 檢查 diff 後提交、推送。

使用者不負責操作 Git 或自行推導技術步驟；AI 應直接完成安全、可逆的操作，並以簡短繁體中文回報結果。
