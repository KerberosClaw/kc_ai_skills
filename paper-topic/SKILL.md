---
name: paper-topic
description: "Use when the user wants to turn an observation, side project or existing experiment data into a research paper and the topic is not locked yet — or when an existing draft has drifted from the original question. Asks why the author wanted to write it in the first place, inventories existing data, checks full texts of the closest prior work claim by claim, finds what others left out, and produces a one-page locked outline the author approves. Scope: empirical papers about LLMs / AI agents. NOT for running experiments (paper-experiment), drafting (paper-write) or polishing prose (paper-proof), and NOT a requirements interview for software (grill)."
version: 0.1.0
status: experimental
triggers:
  - "/paper-topic"
  - "論文題目"
  - "查撞題"
  - "這個可以寫成論文嗎"
---

# paper-topic：先弄清楚想講什麼，再看有沒有人講過

交出一頁**作者點頭的大綱**。後面的實驗、寫稿、校稿都以它為上限。

**CRITICAL：大綱沒有定案前，不設計實驗、不寫稿、不派人重寫。** 讀檔、盤點、查文獻不受限。

跟 `grill` 的差別：grill 是已經知道要做什麼，把細節問清楚。這裡更早一步，把作者真正想講的事挖出來，再看證據與既有研究撐不撐得住。

## 1. 問當初為什麼想做

一次問一題，每題附你的猜測。第一題固定是：**「你一開始是看到什麼，才想寫這個？」**

- 把作者的原話放在大綱最上面，不改寫成術語。原話通常比任何一版前言都準。
- 已有 repo 或舊稿時，先讀 README 第一段、最早的筆記和最早的大綱，找原本的問題。現在的稿子跟原題不同，就把兩者並排給作者看，問哪個才是。
- 作者用聊天的講法回答就好，翻成論文用語是你的事。

## 2. 盤點手上的資料

列一張表：試驗、模型、題數、結果、可不可以公開、已知問題。

- **要捨棄任何一批，逐項寫理由給作者看**，不可以自己丟掉。懷疑某批設定有問題時，先查證是不是真的，不能因為同期的另一批有問題就一起丟。
- 跟主張相反的結果也列進來。
- 寫「只測過一個模型」這類弱點前，先查完全部紀錄。

## 3. 寫出可以被推翻的主張

一篇一句話，再拆成二到五條子主張。每條都要能回答「什麼結果會讓它不成立」。

## 4. 查撞題

照 [撞題查核單](references/collision_check.md) 做，每篇派一位查核者。重點：

- **讀最接近的五到十篇全文**，不能只看搜尋摘要。核對書目正確，不等於查過撞題，兩件事分開做。
- 逐條主張標：已做過且結論相同／已做過但結論不同／部分重疊／沒找到。
- 關鍵原句由你自己在全文裡找到才算數。
- 「沒找到」寫明搜尋範圍，不寫成「首創」。

動手做實驗前查一次，寫稿前再查一次。這個領域新論文出得很快。

## 5. 找出我們多了什麼

**撞題不等於放棄。** 引用對方，指出他們沒做的，再補上去。依序找：

1. **別人只說有問題，沒給解法** → 我們給解法。
2. **別人的目標不同**（例如他們追求答對，我們要行為跟以前一樣）→ 換目標、換指標。
3. **別人用假設的情境** → 我們真的做出那個情境來測。
4. **別人的指標會騙人** → 我們補一個分得出來的。

最好的結果是一個**比得出高下的數字**，附對照組和及格線。方法已有前例就照實寫「應用與測量的新意」。

真的站不住，就給不超過三個替代方向，推薦一個，附代價。

## 6. 定大綱

照 [大綱範本](references/outline_template.md) 寫，存進專案。鎖定的項目：題目、主張、章節、公式、圖表、文獻範圍、名詞表。

- 用詞從作者的講法換成學術用語，附對照表。專案裡的暱稱、內部代號不進論文。
- 章節每一節只回答一個問題，寫在表裡。
- 公式每條都要指得出哪個結果用到它，用不到就不列。

逐項給作者看，**作者明確同意才算定案**。之後要改大綱，先問作者，並記下改了什麼。

## 自我檢查

- [ ] 作者的原話在大綱最上面
- [ ] 捨棄的資料都有理由，作者看過
- [ ] 每條主張都查過撞題，關鍵原句自己核對過
- [ ] 「我們多了什麼」一句話講得完
- [ ] 作者說了同意

## 不要做

- 沒跟作者討論就派人整篇重寫。
- 為了好做，把題目縮成手上資料剛好夠的樣子，卻沒告訴作者。
- 查到前例就勸作者放棄，或查到前例卻輕描淡寫帶過。
