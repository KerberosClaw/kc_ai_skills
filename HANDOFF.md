# HANDOFF — kc_ai_skills 維護接手

> 給接手繼續整理這個 repo 的 agent。讀這份就知道現況＋剩餘工項＋紅線。
> 建立：2026-07-15；更新：2026-07-30（frontmatter 一致性 + 第二輪 pattern lint 已收）。

## 2026-10-29 現行流程

新增 experimental `review-gate`：fresh 盲審 → 繼承主對話的唯讀複核 → main 修正／驗證。派工與程式碼各保留專業判準、原始 findings 與逐條處置；預設最多三輪，不以零意見或輪數到頂冒稱通過。唯讀乾跑確認協作與合成反例處置，未證明修後收斂、避免回歸或實機交付。

日常入口為 grill → main 工單 →（使用者決定要不要、審幾輪）review-gate → 執行與驗收；spec 留作完整 lifecycle，完整規格／計畫／tasks 和實作後各接同一顆審查。goal-engineer 入口與模板退役，歷史可由 Git 取回；執行、停止／恢復與通知參考搬到 grill/references，通知 helper 只換位置與註解、沒有發送測試。PRD 只修正引用，不新增審查；ADR、文件盲測與 doc-qa 不改。router 0.7.0、grill 0.2.0、spec 1.10.0、align 0.4.1、prd-create 0.3.2、prep-repo 2.3.3。2026-11-19 起 review-gate 審不審、審幾輪改由使用者決定，呼叫方附建議問過才審（grill 0.3.0、spec 1.11.0、router 0.9.0、prd-create 0.4.0、review-gate 0.2.0）。2026-12-04 起程式碼審查第一步改用主機內建審查（失敗由盲審兜底）；複核只把擋交付的判 FIX，其餘記錄；無人值守遇不可逆決定又沒有預設時回報不交付（review-gate 0.3.0、spec 1.11.1）。2026-12-09 起 review-gate 開頭加第 0 步：使用者沒決定要審就先停下來問，小幅實作建議不審（review-gate 0.3.1）。

新 skill 使用標準 frontmatter（版本／狀態放 metadata），以 skill-creator 驗證器檢查；既有 skill 沿用自己的欄位，不為本次工作全庫改格式。安裝／升級要同時提供 review-gate，其他主機的舊 goal-engineer 複本／symlink 需在切換時移除；PR 內容不代表遠端主機已更新。

下列各日期段落是歷史快照，其中舊路由與正典位置由本節取代，不當成現行指示。

## 2026-07-30 歷史快照

以下 24 顆與全數一致性是當日盤點，不是現行數量；新增 skill 後請以各根目錄 SKILL.md 與雙語 README 索引核對。

- 24 顆 skill、public、MIT、雙語 README（`README.md` + `README_zh.md`）。
- **Frontmatter 已全數一致**（原 handoff 的三個待辦已於 #23 收）：24 顆全有 `version` / `status` / `triggers`；triggers 全為 YAML block list；status↔version 語意對齊（`stable` = 1.0+、`mvp` = 0.x）。
- **第二輪 pattern lint 已收**：補齊 anti-patterns / Important rules 缺口（ctf-kit / job-scout / llm-benchmark / repo-scan / skill-cron / prep-repo / spec / md2pdf），補對稱 routing 指路（rewrite-tone↔rewrite-tw、adr、diagnose）。
- adr / diagnose / grill 三顆從 mattpocock/skills 內化重寫，是這批的 canonical 範本。

## 剩餘工項（判斷後刻意不做的，接手者要動再評估）

- **大單體是否拆 `references/`**：`gpt-image-gen`（42KB）、`conference-report`（23KB）、`spec`（21KB）、`md2ppt`（20KB）、`prd-create`（19KB）、`ctf-kit`（19KB）皆 > 5KB。但 checklist 的判準是「> 5KB **且有進階/少用段落**才拆、緊湊單體可豁免」——這幾顆多為前後相依的單一流程文件，硬拆會傷可讀性。**逐顆判斷、非無腦全拆**；ctf-kit 已把細節外放到 `docs/`（vmp-guide 等）、主檔留骨架，是可參考的折衷。
- **`md2ppt` 寫死絕對路徑**（`~/.venv_pptx`、`~/.claude/skills/md2ppt/...`）：public repo 可攜性差，但改動牽動同目錄多支 script 的 import，屬需要一起驗的重構、未在本輪動。對照 `skill-cron` 用 `${CLAUDE_SKILL_DIR}` 的寫法作為目標型態。
- **description 深度一致性**：多數已帶 NOT-for 路由，少數（rewrite-tone 等薄工具）仍是一行——薄殼可接受，不強制拉長。

## 已經好的（別動壞）

- #21 的規劃類 skill 決策框、mattpocock 出處標註（Acknowledgments／README 工程紀律段的 attribution）——別砍。
- adr / diagnose / grill 是範本，其他對齊它們、不是反過來。

## 紅線

- 🔴 **public repo**：範例／fixtures 一律抽象、虛構——**禁真公司／客戶／內部 ticket／真人**（見 memory `feedback_public_skill_examples`）。寫前寫後各 grep 一次禁用詞。
- 🔴 **PR-driven**：branch + PR、不直接 push main（此 repo commit 尾帶 `(#N)`）。
- 🔴 **雙語同步**：改 `README.md` 必同步 `README_zh.md`。
- 改任何 SKILL.md 內容 → bump version（doc 澄清走 patch、新增段落走 minor、breaking 走 major）。

## 2026-09-12 文件工作流程更新

新增 [project-docs](https://github.com/KerberosClaw/kc_ai_plugins/tree/main/plugins/doc-qa/skills/project-docs)（2026-09-23 已移至 doc-qa plugin）：盤點既有專案並補齊有證據的 Markdown／Mermaid 文件，沿用組織模板、增量維護。參考目錄與驗證方法保留在 skill 的 references/；搬移／安裝需整個資料夾。[workflow-router](workflow-router/SKILL.md) 0.2.0 已加入現況文件分流，已核准文件工作可直接續跑。新 feature 設計與公開發布整備仍分別走 spec／prep-repo。

## 2026-09-23 搬遷到 plugin

`project-docs` 與 `md2pdf` 移到 [kc_ai_plugins](https://github.com/KerberosClaw/kc_ai_plugins) 的 `doc-qa` plugin（連同新公開的 `qa` 與 Playwright MCP），本 repo 刪除這兩個資料夾，正本以 kc_ai_plugins 為準。README 保留兩列並標 📦 指向新位置；workflow-router 0.2.1、prep-repo 2.3.2 補上 plugin 內的呼叫方式。之後若再把 skill 包成 plugin，照同樣做法：搬過去、這邊留 📦 列、README 的 Plugins 表加一列。

## 2026-09-29 判準外置（薄 skill、厚判準）

原則：`SKILL.md` 只寫步驟，「怎樣才算過」放 `references/` 或 `docs/`，同一套判準只留一份。步驟裡用到判準的地方要寫「先讀那份」，不能只在檔尾列參考資料，否則 agent 不讀就審。

- **ctf-kit 0.5.0**：「提方案前的 checklist」與「安全邊界」原本本體與 `docs/workflow-rules.md` 各一份且已分歧（5 條 vs 6 條），合併成聯集，只留在 `docs/workflow-rules.md`。
- **spec 1.5.0**：四份文件範本搬到 `templates/`，審查與驗收判準搬到 `references/review.md`，實作守則搬到 `references/implement.md`；本體 547 → 331 行，重複講三遍的規則收成一次。
- **prd-create 刻意不動**：§13 摘要了 `goal-engineer/references/loop-run-protocol.md`，但 README 教使用者單獨複製一支 skill，跨 skill 引用在別人機器上會斷。摘要只有一行、漂移風險低；哪天抓到兩邊不一致，再改成「複製一份進 `prd-create/references/` 加比對腳本」。


## 2026-10-15 文件與實作對齊

新增 [align](align/SKILL.md) 0.2.0：手動或無人值守檢查整個 repo，依實作修既有文件，跨 repo 引用可讀查證，修改外 repo 另取授權；歷史衝突保留原文加註，已部署環境唯讀。`workflow-router` 0.6.0、`spec` 1.9.0 與 `goal-engineer` 1.3.0 接好 frozen build 主線：確認 spec → 交接給執行 agent → 實作／AC 驗證 → `doc-qa:qa` → align → 收尾回報。goal-engineer 的 lean build 模板要求記錄執行端 skill 位置／版本、QA 環境與授權、證據輸出與最後回報；測試全綠不可代替實機 QA，generate-and-select 不套這條流程。未新增開票、結案或歸檔程序。project-docs 保留廣義文件盤點／補建與手冊工作，align 專注既有文件飄移；不預設兩者都跑。判準放 align/references/criteria.md，雙語 README 同步。

ADR 0.3.0 補上設計／實作中重要已定決策的條件接入，依原判準記錄／引用並返回原階段；不合格留原計畫，不用 ADR 批准未定或越權決策。QA 可涵蓋 Web／桌面：Web 為 Playwright MCP，桌面為具 computer-use 的 Codex 執行端（需 doc-qa plugin 0.2.0+ 的 QA 0.5.0+）；跨 UI QA 建議 Codex，仍須驗能力。QA 從需求／spec 推案例，project-docs 並非前置必經；PRD 與拆工項也是依交付物分支，不是依是否有人類工程師分工。

spec 自動產出 FR／AC、實作計畫與 tasks；簡單功能的計畫內嵌 spec.md，複雜才獨立 plan.md，既有布局不自動遷移。實作／dispatch／report 全部承接唯一計畫位置，tasks 保留進度與引用；判準只放 spec/references/review.md。完整 Mermaid 與 26 顆 repo skill＋3 顆 doc-qa skill 的分類索引維護在 [workflow-router/docs/workflow.md](workflow-router/docs/workflow.md)，router 與雙語 README 連過去，不另複製流程圖。

### 同日 PR review 修正

現行版本：align 0.2.1、workflow-router 0.6.1、spec 1.9.1、goal-engineer 1.3.1、adr 0.3.1。配合 doc-qa 0.2.1／QA 0.5.1／project-docs 0.3.2：無 UI 範圍由 QA 查證後記不適用，承接原 AC／適用驗證，不要求 UI driver；有 UI 卻缺工具仍是未測。這裡的無 UI 指受測產品／影響範圍，不是 agent 執行方式；Claude Code bg session 測 Web 仍用 Playwright。BLOCKED 不算通過，報告交付與 QA 出口分開，判準只由 QA references 維護。

手冊描述實際可用流程與已知限制；需求／AC、另行授權的盲測驗收腳本保留預期。歷史 ADR 可加有日期與證據的現況註記，原決策不覆寫、改決策仍須新 ADR。goal-engineer 的規格缺口回原 spec／既有需求來源，不再強制導往 PRD；舊設計／提案頁已加現況註記。generate-and-select 與共用迴圈協定維持原樣。

## 2026-10-16 實跑驗收後修正

用 Claude Code 背景 session 實跑「凍結 spec → QA → align → 收尾」，分別測了工具齊全與缺 Playwright 兩種情境。lean build dispatch 模板 §5 原本標題寫整段硬擋，第 4 項缺 UI driver 的處理卻和 §7.1「仍可接 align、收尾回報未完成」互相矛盾。現在改成第 0〜3 項硬擋，第 4 項記下缺口並發 🟡 後續跑，收尾以 🔴 回報未完成。goal-engineer 1.3.2。QA 端的兩個缺口（開跑前先存發現與案例、Playwright 截圖存檔位置）改在 doc-qa plugin 處理，本 repo 引用的最低版本不變。

align 0.3.0：文件類型的認定改成看文件本身。只有標題、開頭說明或狀態欄位標明是歷史紀錄、已結案或 ADR 的，才保留原文加註；其他一律當現況文件直接改內文，日期、檔名、所在目錄或內容看起來舊都不算標明。純未來計畫同樣要文件自己標明。其餘版本同 2026-10-15。

## 2026-10-16 align 範圍選擇

實際用 align 處理一次「刪掉幾個未進版控的目錄」：起因明確、影響只在少數文件，硬套全庫盤點不划算，自己縮小範圍又沒有規則可循。align 0.4.0 新增兩種範圍：**觸發範圍**（從觸發事件列搜尋鍵、全 repo 找引用、只修命中的文件，範圍外落差只回報）與**全庫重掃**（原流程）。手動呼叫時開跑前先問 user，請求已講明就不問；無人值守不問，照 dispatch 指定，未指定就全庫，所以 spec／goal-engineer 主線行為不變。觸發範圍的覆蓋判準放 `align/references/criteria.md`，其中「宣稱無法還原前先查所有分支與備份」也是這次實跑學到的。workflow-router 0.6.2 與雙語 README 同步。
