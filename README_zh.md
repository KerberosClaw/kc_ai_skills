# AI Skills：真的會做事的那種

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

[English](README.md)

一組解決真實問題的 AI agent skill — 不是那種「幫我摘要這份 PDF」的 skill，而是「幫我掃一下 repo 有沒有把 API key 推上去」的那種。適用於任何支援 skill / prompt 載入的 LLM 客戶端，雲端本地都行。

> Skills 遵循 [Claude Code skill 規範](https://code.claude.com/docs/en/skills)（SKILL.md + scripts/），但概念不限定於特定框架。把它們想成你的 AI 真的會照著做的 checklist。

> **安全聲明：** 這些 skills 設計用於本地開發和受信任的內網環境。與外部服務互動的 skill（如 `searxng`）預設採用安全設定（TLS 驗證啟用），但不包含額外的認證機制。部署到敏感環境前請先檢閱各 skill 的設定。

## Plugins

部分 skill 已改成 **plugin** 發佈，放在 [kc_ai_plugins](https://github.com/KerberosClaw/kc_ai_plugins)。一個 plugin 把同一件工作用得到的 skill 和它們需要的 MCP 包在一起，Claude Code 和 Codex 都能一次裝好。

| Plugin | 包含的 skill | 安裝 |
|---|---|---|
| [doc-qa](https://github.com/KerberosClaw/kc_ai_plugins/tree/main/plugins/doc-qa) | `project-docs`、`qa`、`md2pdf` | `/plugin marketplace add KerberosClaw/kc_ai_plugins`，再 `/plugin install doc-qa@kc-ai-plugins` |
| [owl](https://github.com/KerberosClaw/kc_ai_plugins/tree/main/plugins/owl) | `brief`、`run`、`accept` | `/plugin marketplace add KerberosClaw/kc_ai_plugins`，再 `/plugin install owl@kc-ai-plugins` |

已經搬進 plugin 的 skill 仍列在下面，標 📦 並連到新位置。只想要單一 skill，一樣可以到那邊複製整個資料夾。

## Skills

依「你想完成什麼」分組 — 每個 skill 仍是獨立的根目錄資料夾，分組只是張地圖。

**先看這裡：** [完整流程圖、文件分工與 skill 地圖](workflow-router/docs/workflow.md)。同一份指南涵蓋本 repo 的 26 顆 skill，以及另裝 doc-qa、owl 兩個 plugin 的 6 顆；整包是選單，不是每個專案都要全部跑一遍。

### 工作流入口

| Skill | 它到底幹嘛 |
|-------|----------|
| [workflow-router](workflow-router/) | 給最容易混的中間地帶當入口：PRD、SD、FR、AC、ADR、拆票、實作、release、無人值守。它最多問一個澄清問題，告訴你該用哪顆 specialist skill，用白話說原因，然後交棒。它刻意不自己寫 PRD/spec/ADR |
| [align](align/) | 讓既有文件跟上已驗證的實作與 hotfix。手動呼叫，或無人值守任務 QA 後跑一輪。手動時先問要只對齊某次改動影響到的文件，還是全庫重掃；無人值守預設全庫。沿引用跨 repo 查證，只改授權 repo 的文件。歷史衝突保留原文加註，已部署環境唯讀；外 repo 文件飄移先回報，另獲授權才改。結果併入任務完成回報，不新增排程 |
| 📦 [project-docs](https://github.com/KerberosClaw/kc_ai_plugins/tree/main/plugins/doc-qa/skills/project-docs) | *已移至 `doc-qa` plugin。* 把既有專案補成有人看得懂的文件，而且分兩種讀者。給維護者的是技術文件：掃描全專案、對照證據與缺口，更新有交叉連結的 Markdown、Mermaid 圖、介面／資料／維運與發布交接。給終端使用者與管理者的是操作手冊：動手前要先具備什麼、逐步操作與畫面、卡住時怎麼判斷。沿用公司模板，未知就明說，增量更新；技術文件預設正體中文，GitHub 文件加英文摘要 |

### 生成與創作

| Skill | 它到底幹嘛 |
|-------|----------|
| [gpt-image-gen](gpt-image-gen/) | 先把模糊需求收斂成精準的雙語 prompt，跟你來回改到明確說「生」才真的執行；拍板後依宿主走原生路徑：Codex 直接呼叫目前 session 的 built-in `image_gen`，Claude Code 則維持背景 Codex CLI 流程，不再讓 Codex 疊一層 Codex。支援文生圖、圖生圖與精確改圖；本機 artifact 可用時會驗尺寸、透明度與像素保真，改圖一律保留 png。 |
| [character-lora](character-lora/) | 把原創角色從「一個點子 + 一張定版 look」帶到一顆能跨角度跨場景守住身份的 LoRA。orchestrate 整條 pipeline — 定義 → 多角度資料集（出圖 delegate 給 gpt-image-gen）→ caption → 該 base 的訓前功課 → 本機 GPU 訓練 → 驗收 — 每個燒錢步驟都 gate。鐵律：訓練前先讀那個 base 自己的訓練文件，憑印象配參數就是角色每次「抽籤」的元兇 |
| [rewrite-tw](rewrite-tw/) | 正體中文（台灣）校閱，門檻故意調高：只挑真的會讓讀者讀錯的語病（主詞遺失、句子斷裂、量詞誤用、連接詞邏輯反了），加上台灣工程師根本不會那樣講的用詞。純風格偏好、標點細節、沒有好中譯的英文詞一律放行。引用來源的原詞只提示不逕改，免得跟出處對不上。先出唯讀報告，你點頭才動檔案 |
| [paper-topic](paper-topic/) | 論文還沒定題，或稿子越寫越不像當初想講的，先走這顆。先問「你一開始是看到什麼才想寫」，盤點手上資料，把最接近的論文讀完全文、逐條主張比對有沒有人做過，再找出別人漏掉、我們補得上的那一塊，最後鎖成一頁你點頭的大綱。目前 experimental |
| [paper-experiment](paper-experiment/) | 論文的實驗怎麼跑才不會白跑。先寫一頁設計和「結果出來怎麼解讀」，逐則檢查模型實際收到什麼，題目凍結後才開跑，而且一定先小跑，過門檻再問你要不要放大。目前 experimental |
| [paper-write](paper-write/) | 照鎖好的大綱寫論文，不是寫工作紀錄：一節只講一件事，公式先講白話，文獻逐筆上網核對，先寫母語版再寫英文版。寫完交給 paper-proof，不能自己說讀起來很順就算數。目前 experimental |
| [paper-proof](paper-proof/) | 論文校稿。AI 讀者不會卡住，問它通不通順一律說通順，所以先用已知的爛句子考讀者，考過才用；外行讀者、名詞、審稿人、數字圖表、文獻、中英對照分開審，一人只看一種。只改句子，不加段落不動數字，最後挑一頁給你自己讀。目前 experimental |
| [rewrite-tone](rewrite-tone/) | 把你乾巴巴的技術文件變成別人真的想讀的東西。踩坑故事永遠比白皮書好看 |

### 文件與簡報

| Skill | 它到底幹嘛 |
|-------|----------|
| 📦 [md2pdf](https://github.com/KerberosClaw/kc_ai_plugins/tree/main/plugins/doc-qa/skills/md2pdf) | *已移至 `doc-qa` plugin。* 把你的 Markdown 轉成不像 2003 年電腦產出的 PDF。自動處理 Mermaid 圖表、CJK 字型、ASCII art 轉換 — 因為我們已經幫你把所有詭異的 edge case 都踩完了 |
| [md2ppt](md2ppt/) | md2pdf 的吵鬧弟弟。把你的 Markdown 報告變成簡報品質 .pptx，透過互動式設計對話 + 可重用的 Python build script。Generic markdown→pptx 工具（Marp、pandoc）產出來的 slide 技術上對但視覺上爛 — md2ppt 跟你一張一張對話討論 layout，然後吐一份 hand-coded script，內容改動 re-run 5 秒重產。可選 LibreOffice self-check。Brand template 整合走 ad-hoc helpers — 試過 prescribed workflow，5 輪「等等這不是 cover layout」後退掉 |
| [conference-report](conference-report/) | 你去了場研討會，錄了演講、拍了投影片，回家抱著一堆音檔加糊掉的照片，外帶一句「改天再來整理」的空頭支票。這個 skill 幫你重建忠實的逐場筆記（投影片畫面 + 講者逐字稿，還會標出 Whisper 的幻覺，免得你引用到機器的白日夢），然後在動筆前先問清楚你到底要哪種報告 — 單場、整天、還是跨天綜合 |

### 規格與交付

| Skill | 它到底幹嘛 |
|-------|----------|
| [prd-create](prd-create/) | 把一堆會議紀錄、散落的對話訊息、hand-waved 的需求，拼成一份照你 org guideline 的結構化 PRD — 缺的它 quiz 你、不亂編，stakeholder 衝突 surface 給你拍板、不擅自選邊，最後 sanitize + 發布到 ADO Wiki。純 prompt-driven、無 Python。prd-create → prd-breakdown → ADO 這條 chain 的前半 |
| [prd-breakdown](prd-breakdown/) | 拿一份完成的 PRD，沿 vertical slice 拆成 Azure DevOps 工作項（HITL/AFK 標記 + blocked_by 依賴），再用 az CLI 推上去 — fingerprint 標記做 idempotent、重跑不會重複建項。prd-create → prd-breakdown → ADO 這條 chain 的後半 |
| [spec](spec/) | Spec-driven 開發流程 — 從模糊想法到驗收結案。一個指令，自動判斷專案狀態，引導你走完：需求釐清 → 審查 → 實作 → 驗收 → 結案報告。因為「先寫再說」就是你之後要全部重寫的原因 |
| [review-gate](review-gate/) | 派工前與實作後共用的雙 agent 審查：程式碼先用主機內建審查找問題（失敗改用盲審），派工與需求由盲審找；有脈絡的複核者逐條判處置，main 只修擋交付的，其餘記錄。要不要審、審幾輪由你決定，呼叫它的 skill 會附建議先問你。實驗版，不取代測試或 UI QA |

> 不確定用哪顆時，先用 `workflow-router`。日常可走 `grill` →（有畫面的功能先過 UI spec 核可）→ main 寫工單 →（你決定要不要過、過幾輪）`review-gate` → 執行與驗收。要完整開發生命週期才用 `spec`；正式 PRD／ADO、重要決策、除錯、QA 與文件維護仍走各自入口。無人值守不再新增派工作者 skill；已核准工作沿原授權續跑。

`project-docs` 也會更新既有文件，但任務包含判斷缺哪些技術文件、手冊與交接資訊並補建；`align` 則專注核對既有文件與實作、修正飄移，不重新規劃整套文件。兩者都會看程式、都能修文件，不需要每次修改都兩顆各跑一輪。

QA 從已核准需求／spec 推案例，所以 project-docs 不是 QA 必經的前置階段；實跑素材也可在之後回補手冊。自己的 feature 可直接走 spec，prd-create 看是否需要產品 PRD 交付，prd-breakdown 看是否需要工項／ADO，不由人類或 agent 執行來區分。重要且已定的技術取捨才接 ADR，記錄並連回計畫後返回原階段；ADR 不取代需求、AC 或實作計畫。

操作手冊描述該版本可用的行為與已知限制；核准需求／AC 及選用的盲測驗收腳本保留預期行為，align 不改預期替缺陷背書。歷史 ADR 原文保留，允許加有日期與證據的現況註記；決策改變仍需新 ADR。功能規格缺口回原 spec 補齊，不強迫另寫產品 PRD。

呼叫 spec 就會自動產生實作計畫與 tasks。簡單功能把計畫放在 spec.md，複雜才獨立 plan.md；需求／FR 與 AC 仍在 spec，進度仍在 tasks.md，計畫只引用需求不重抄。已有、已確認的文件布局照舊，不自動合併歷史檔案。

### 工程紀律

> 這一組是交付流程前、中、後都會用到的行為護欄。`grill` / `diagnose` / `adr` 的紀律機制參考 [mattpocock/skills](https://github.com/mattpocock/skills)（MIT），中文重寫、並調整成本 repo 慣例。

| Skill | 它到底幹嘛 |
|-------|----------|
| [grill](grill/) | 「先討論」的制度化。你丟個模糊想法，它不准自己動手，一次問你一題、每題附建議答案，問到雙方理解一致才放行。最鋒利的一條規則：grep 查得到的事不准問你 — 拷問你之前先拷問 filesystem。詞彙飄了還會順手幫 repo 養一本 CONTEXT.md 詞彙表。有畫面的功能，畫面跟後端同一輪談完，先出 HTML 設計稿給你核可才派工；要不要過 review-gate、過幾輪也會先問你 |
| [diagnose](diagnose/) | 先架測謊機，再准審問。沒有一條能重現症狀的指令之前，禁止提任何 root cause 理論；要猜也得一次列 3-5 個假說、附可否證預測、排好序先給你過目。專治 AI（和人類）讀兩眼 code 就宣稱「找到原因了」的老毛病 |
| [adr](adr/) | 幫你記架構決策，但它的第一件事是勸你別記。三重閘（難回頭 / 沒脈絡會困惑 / 真實取捨）全過才動筆，預設格式是標題加三句話 — ADR 的價值在「記下為什麼」，不在填滿模板。特別會盯兩種東西：刻意偏離顯然路徑的決策、和被否決的方案 |
| [prep-repo](prep-repo/) | 按實際交付物檢查去敏、安裝、文件與圖表渲染、相關測試和 CI；分清阻擋發布與一般修飾，讓審查過的檔案一路對到 commit、push、發布，不會為了一行普通署名去改寫歷史；驗收既定語系與英文摘要＋正體中文技術正文 |

### 研究與安全

| Skill | 它到底幹嘛 |
|-------|----------|
| [searxng](searxng/) | 讓你的本地 LLM 能搜尋網路，而且不用把搜尋紀錄送給 Google |
| [repo-scan](repo-scan/) | 安裝之前先幫 GitHub repo 做安全掃描。靜態分析、依賴審計、供應鏈風險、Issues 漏洞回報、維護者健康度 — 因為 `npm install 不知名套件` 不該是一場賭博 |
| [ctf-kit](ctf-kit/) | Windows 應用程式驗證繞過的實戰 playbook — VMProtect、Themida、網路驗證，都能打。從 67+ 次失敗中淬煉出來的，省你重踩一遍。附帶即用型 Frida 偵察腳本和零依賴 PE 分析器。搭配 [ljagiello/ctf-skills](https://github.com/ljagiello/ctf-skills) 覆蓋更廣的 CTF 場景 |
| [job-scout](job-scout/) | 投履歷之前先把公司查清楚。薪資、評價、紅旗、財務狀況 — 就是你上次面試前應該做但沒做的功課 |

### AI 知識庫衛生

| Skill | 它到底幹嘛 |
|-------|----------|
| [memory-lint](memory-lint/) | AI memory 養久了會堆積重複規則、過時的「進行中」專案、孤兒檔案。這個 skill 把它們全部掃出來，免得 Claude 哪天很有自信地把錯的規則搬出來打臉你。分三段：掃描階段純 read-only，也是預設行為；只有你點名的 finding 才會真的動檔案，改完再交給獨立行程複驗，沒過就回退 |
| [llm-wiki-lint](llm-wiki-lint/) | Karpathy 的 LLM Wiki pattern 有個盲點 — 超過 15 頁之後，陳舊聲明、孤立 cross-ref、缺失主題會默默腐爛。這個 skill 是 lint pass：矛盾、source traceability、data gap、frontmatter 完整性、index drift。針對 `raw/` + `wiki/` + `schema` 三層 repo。純 read-only。搭配 [memory-lint](memory-lint/) 做 full-stack AI 知識庫保健 |
| [llm-benchmark](llm-benchmark/) | 在你浪費 30 分鐘下載一個塞不進 GPU 的模型之前，先搞清楚哪個 Ollama 模型適合你的顯卡 |
| [wrap-up](wrap-up/) | 你昨天查了六小時才搞懂的事，compact 之後只剩一行摘要 — 隔天的 session 只好從頭再推一次，而它需要的那張底圖還躺在桌面，等你下週大掃除順手刪掉。這個 skill 在你收工前把產出收進專案（照你專案自己的規矩搬、接雙向 ref、把躺在草稿裡的結論併回正式文件），然後派一個完全不知道發生過什麼事的 sub-agent，從入口檔開始考試。判準是行為性的：不是「連結都通了」，是「陌生人接得住」。答對還不算過 — 講不出依據在哪個檔，就代表下次還是找不到。這條是我們自己重踩同一個坑之後才寫的 |

### 自動化與監看

| Skill | 它到底幹嘛 |
|-------|----------|
| [skill-cron](skill-cron/) | 一個管理器統治所有排程。註冊任何 skill 做 crontab 定時執行 + Telegram 推播 — 因為 `claude -p` 不支援 `/skill` 語法，總得有人把橋搭起來。設定存 `~/.claude/configs/`，日誌自動輪替，crontab entries 自動管理 |
| [ios-resign](ios-resign/) | 免費 Apple ID 簽的 App 有個沒寫在說明書上的功能：第七天自動變成閃退產生器。這個 skill 讓重簽變成一句話：在專案資料夾說「重簽」，它就編譯、簽章、裝到你列好的 iPhone 並打開。專案設定 `resign.yaml` 進版控，手機寫在不進版控的 `resign.local.yaml`，換台電腦不用動專案檔。它只肯用免費個人團隊簽，同一個 Apple ID 底下的公司團隊碰都不碰；裝之前先數手機上的自簽 App 是不是已經滿 3 個，免得編了五分鐘才被 Xcode 打槍。每種失敗都有固定的結束碼和白話的下一步，而「手機還沒信任開發者」算部署成功，不算失敗（我們被這個假警報騙過一次）。第一次用就跑設定模式：它讀 Xcode 專案起草設定給你確認，Apple ID 登入、手機上按信任這些只有人能做的事，一步一步帶你做。Claude Code 和 Codex 都能用；App Store 和 TestFlight 不歸它管 |

`goal-engineer` 入口已退役；派工、執行、停止／恢復與通知的紀律改由 [owl plugin](https://github.com/KerberosClaw/kc_ai_plugins/tree/main/plugins/owl) 提供，grill 的交接參考只保留沒裝 owl 時的最小底線，舊候選擇優模板可從 Git 歷史取回。review-gate 目前為 experimental，先完成了唯讀乾跑，尚未證明修後收斂與回歸防止效果。

審查呼叫方需同時安裝完整 `review-gate` 資料夾（含 references）；只複製 grill 或 spec 不會自動安裝它。沒有 subagent／脈絡隔離能力時不能把自審當雙 agent。

## 安裝

拿你需要的，不需要的不用管：

```bash
git clone https://github.com/KerberosClaw/kc_ai_skills.git

# 範例：安裝到 Claude Code（使用者層級）
cp -r kc_ai_skills/prep-repo ~/.claude/skills/

# 範例：安裝到 OpenClaw（workspace 層級）
cp -r kc_ai_skills/searxng ~/.openclaw/workspace/skills/
```

> **完整開發交接：** 已定需求 → main 工單與（你選要審時）`review-gate` → 實作／AC 驗證 →（你選要審時）程式審查 → 適用的 `doc-qa:qa` → `align` → 收尾回報。執行端需有被呼叫的完整 skill；缺工具／未實跑保留缺口，單元測試不能取代 UI QA。`align` 也可獨立呼叫，不新增開票、結案或歸檔門檻。

> **QA 執行端：** 跨 Web／桌面 QA 建議 Codex。Web 用 Playwright MCP；原生桌面／跨 App 需實際具備 computer-use 工具的 Codex session。本流程需 doc-qa plugin 0.2.1+／QA skill 0.5.1+ 的適用性與出口規則。Claude Code bg session／agents 測 Web 仍走 Playwright；查證受測產品範圍確實無 UI 時才記 UI QA 不適用，保留原 AC／整合驗證證據，再 align 與收尾；有 UI 卻缺工具仍是未測，阻塞案例不能算通過。開跑先查能力，plugin 不內附 computer-use server，也不保證所有目標都可操作。

> **命名提示：** 複製時可自行加上前綴重新命名（如 `my_prep-repo`）。不會壞掉的。大概。

> **其他客戶端：** 從 SKILL.md 開始，並讓模型能按需讀取它引用的檔案。skill 資料夾可能還包含 references、scripts 或 assets，只貼 SKILL.md 會漏掉必要指引或工具；客戶端也需要支援該 skill 用到的能力。

## Skill 結構

每個 skill 遵循一個簡單到不行的規範。會寫 markdown 就會寫 skill：

```
skill-name/
├── SKILL.md          # Frontmatter（name, description, version, status, triggers）+ 指令
└── scripts/          # 可執行腳本（選用）
    └── script.py
```

## 相關專案

- [kc_tradfri_mcp](https://github.com/KerberosClaw/kc_tradfri_mcp) — 「把客廳的燈打開」— 對，我們真的讓 AI 去做這件事了
- [kc_openclaw_local_llm](https://github.com/KerberosClaw/kc_openclaw_local_llm) — 我們測了 13 個本地 LLM，只有 2 個能穩定呼叫 tool。完整報告在這裡
```
