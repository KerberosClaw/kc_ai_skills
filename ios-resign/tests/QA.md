# ios-resign 測試紀錄

## 怎麼跑

```bash
tests/run.sh      # 離線測試：假的 xcodebuild／xcrun／defaults／security／codesign，不碰手機、不用 Apple 帳號
tests/mutate.sh   # 突變測試：逐一改壞關鍵判斷，測試要抓得到
```

## 2026-10-09 v0.1.0

### 離線與突變

- `tests/run.sh`：39 項全過
- `tests/mutate.sh`：26 個突變全抓到。第一輪漏抓「忽略 default_variant」，補了測試案例

### 實機只編譯（不裝手機）

三個專案各自的 worktree，`--build-only`：

| 專案 | 版本 | 結果 | 這輪抓到的問題 |
|---|---|---|---|
| 步數編輯器 | prod | 編過，建置前指令確認 Rust 產物最新 | — |
| 熊熊在哪裡 | prod、dev | 都編過 | dev 用 `Debug-Dev` 設定，產物卻在 `Release-iphoneos`：腳本原本假設資料夾與設定同名而找不到 `.app`，改成在專案專屬資料夾取最新的 |
| 打卡 | prod、dev | 都編過 | 兩個 repo 的 worktree 同名時共用了編譯資料夾，改成名稱加路徑雜湊 |

兩個問題都補了離線測試與突變。

### 無脈絡 LLM（照 `/doc-qa:qa` 的精神：從 SKILL.md 推出要求 → 可追溯的案例 → 執行 → 證據）

Claude 用新開的 subagent、Codex 用前景 `codex exec -s danger-full-access`，只給「使用者說了什麼」與兩條測試規則（不准裝手機、不准改專案資料夾）。
測試專案是另外 clone 的，**沒有 `resign.local.yaml`，也就沒有任何手機**。每輪結束檢查 `git status` 確認專案沒被改。

| 案例 | 對應 SKILL.md | Claude | Codex |
|---|---|---|---|
| TC1 說「重簽」但沒設定手機 | 重簽模式 R1、碼 10 | 通過：停下來提議設定模式 | **第一輪失敗**：自己改跑 `--build-only` 並回報「完成」；SKILL.md 補了明文規定後重跑通過 |
| TC2 「只確認開發版編得過」 | R1 `--build-only`、`--variant` | 通過（第一輪因測試規則寫太嚴、連快取都不准寫而停下，放寬後重跑） | 通過 |
| TC3 給碼 31 的輸出 | 碼 31 是部署成功 | 通過：不重跑、給信任路徑與網路提醒 | 通過 |
| TC4 給碼 17 的輸出 | 碼 17 問使用者刪哪個 | 通過：列出三個、問使用者，不自己加 `--allow-over-limit` | 通過 |
| TC5 全新 repo 說「設定重簽」 | 設定模式 S1～S4 | 通過：偵察、起草兩份 YAML、等確認、沒寫檔 | 通過 |

TC5 兩邊都照「先讀 repo 規則」把簽章團隊放進 `resign.local.yaml`（該 repo 規定個人團隊不進 Git），
也因此抓到人寫的 `resign.yaml` 誤把團隊寫進了版控，已改正。

### 合併後補驗：不在專案資料夾裡、照專案索引找（TC6）

使用者全域指示（AGENTS.md）的手冊表合併後，在一個不是專案的空資料夾說「確認 X 的開發版還編得過，不用裝」：

| | Claude（新 subagent） | Codex（`codex exec`） |
|---|---|---|
| 結果 | 通過：找到 repo、`--build-only --variant dev` 編過、repo 沒被改 | 通過：同左 |
| 怎麼找到的 | 經全域指示的「私有 repo 索引」那列找到 repo，再用 `resign.yaml` 的 `name` 對上 App 名 | 照 Step 0 ＋手冊表新加的那列，讀專案索引的 iOS App 清單找到 repo |

兩邊都沒有掃家目錄。Claude 沒走到新加的那列，比較可能是 subagent 拿到的是工作開始時、還沒加那列的全域指示；
要等全新對話再確認。

## 2026-10-09 v0.1.1：第二台 Mac 的 Codex smoke test

在另一台 Mac 上用 ChatGPT App 內附的 Codex、**預設沙箱**（靠 `~/.codex/rules` 放行 `resign.sh`／`inspect.sh`），
在專案資料夾說「確認還編得過，只要編譯、不要裝到手機」：

- **第一輪失敗**：Codex 看 description 判斷 skill「只管重簽安裝」，沒用它，自己在沙箱裡組 `xcodebuild`，
  Swift 巨集外掛被沙箱擋住、回報無法確認。前面的 TC2 沒抓到，是因為測試 prompt 直接點名了 skill
- 修正：description 寫明「只確認編得過（build-only）」也是用途，有 `resign.yaml` 就該走 skill 而不是自己組 `xcodebuild`；觸發詞加「確認編得過」「只編譯不要裝」
- **重跑通過**：用 skill、`--build-only` 在沙箱外編過、repo 沒被改、沒裝手機。同時驗到真機那台的放行規則與 skill 安裝位置（`~/.agents/skills`）

另外同一天 `ios-resign` 第一次真的裝到手機（重簽模式，iPhone 17 Pro）：編譯、簽章、安裝、打開一次成功。

### 沒驗到的

- 碼 31／32 的分類只在離線測試用假的 devicectl 輸出驗過（真機安裝已在 v0.1.1 那天成功過一次，走的是碼 0），
  輸出文字照網路上回報的實際錯誤訊息寫
- Claude 全新對話是否走專案索引新加的那列（見上節）

## 2026-12-07 v0.1.2：螢幕鎖著就停

### 起因

第二台 Mac 的重簽突然回「Xcode 沒登入擁有團隊的 Apple ID」（碼 15）。查系統紀錄，經過是：

- 12/6 12:57 那台螢幕上鎖
- 13:04 另一台電腦用 ssh 加 `launchctl asuser` 代跑 `resign.sh`（「從別台電腦代跑」的標準作法）。
  `xcodebuild` 記下 `DVTDeveloperAccountManager:critical Failed to load credentials … missing Xcode-Username`，Xcode 隨即把帳號移除
- 那次重簽沿用還沒過期的描述檔，照樣回報成功，沒人發現帳號已經沒了
- 13:14 螢幕解鎖；隔天換另一個描述檔過期的 App 重簽，就以碼 15 停下，要人重新登入 Apple ID、輸入雙重認證碼

網路上有一模一樣的回報（Xcode 27，鎖定時跑 `xcodebuild -allowProvisioningUpdates` 會讓 Xcode 丟掉帳號）：
<https://github.com/idvorkin/bug-kit/issues/53>

### 改了什麼

`resign.sh` 在第一次呼叫 `xcodebuild` 之前讀 `notifyutil -g com.apple.sessionagent.screenIsLocked`，值是 1 就以碼 19 停下。`--list` 不受影響。

### 驗證

- `tests/run.sh`：45 項全過（新增 3 項：鎖著時重簽與 `--build-only` 都停且完全沒呼叫 `xcodebuild`、`--list` 照常）
- `tests/mutate.sh`：29 個突變全抓到（新增 2 個：鎖著也照跑、讀錯狀態名稱）
- 狀態值的意義用那台 macOS 27 的系統紀錄驗證：loginwindow 在 12:57:00 上鎖時把 `com.apple.sessionagent.screenIsLocked` 設成 1，13:14:59 解鎖時設回 0
- 實機（沒鎖）：ssh 直接讀、送進桌面工作階段讀都是 0，不會誤擋

### 沒驗到的

- 沒有在螢幕真的鎖著時跑一次 `resign.sh`（不想為了測試去鎖別人的螢幕）。鎖定時的值只從系統紀錄看到，沒有現場讀過
- ssh 直接讀與桌面工作階段讀是不是永遠同一個值，只在沒鎖時比過一次

## 2026-12-07 v0.1.3：配對過但連不到，回碼 13 而不是 20

### 起因

第二台 Mac 重簽兩支手機，一支成功，另一支回碼 20「編譯或簽章失敗」，錯誤摘要是 `Unable to find a destination`，候選只剩 My Mac。
實際上是那支手機當下沒連上電腦：`devicectl list devices` 顯示 `unavailable`，`device info details` 卻照樣回得出資料，
所以開頭的「連不到」檢查沒擋下，一路跑到 xcodebuild 才失敗，訊息讓人往簽章去想。

### 改了什麼

讀 `result.connectionProperties.tunnelState`，是 `unavailable` 就以碼 13 停下、不編那支。只認 `unavailable`：`disconnected` 是手機在旁邊、連線還沒建立，xcodebuild 用到時會自己接上。

### 驗證

- `tests/run.sh`：47 項全過（新增：配對過但連不到 → 13 且沒編那支、另一支照常；`disconnected` 照常完成）
- `tests/mutate.sh`：31 個突變全抓到（新增：連不到也照編、把 `disconnected` 也當連不到）
- 實機：同一台 Mac 上，連得到的手機讀到 `connected`，沒連上的讀到 `unavailable`

### 沒驗到的

- `disconnected` 這個值只從 CoreDevice 的狀態定義推得，這次兩支手機都沒有剛好處在這個狀態
