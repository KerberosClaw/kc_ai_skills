---
name: paper-proof
description: "Use when a paper draft exists and the user wants it proofread or says it reads awkwardly (不通順 / 繞口 / 看不懂 / 審稿 / 校稿). Runs separate single-purpose passes — lay reader, coined terms, referee, numbers/equations/figures, references, bilingual consistency — with readers that must first pass a calibration test on known-bad sentences, then edits sentences only. Scope: Chinese and English drafts of empirical AI papers. Does not add sections, equations or experiments, and does not change numbers or claim strength. NOT for choosing a topic (paper-topic), general Taiwanese-usage checks (rewrite-tw) or casual tone rewriting (rewrite-tone)."
version: 0.1.0
status: experimental
triggers:
  - "/paper-proof"
  - "校稿"
  - "審稿"
  - "論文不通順"
---

# paper-proof：改到別人真的看得懂

**CRITICAL：只改句子。** 不加段落、公式、圖表、實驗，不改數字與主張強度。審稿意見要動到大綱時，列出來問作者。舊版保留，新版另存。

## 為什麼不能只叫 AI「幫我審一下」

AI 幾乎不會卡住。再繞的句子它一次就讀懂，然後回報「通順」。所以要做到三件事：換問法、先考讀者、一個人只看一個面向。

## 1. 先掃形狀

```bash
python3 scripts/shape.py 稿件.md
```

它列出太碎、一句塞太多數字、壓縮句、重複解釋的候選。**數字只當線索，不為了達標灌水或硬拆。** 判讀見 [句子怎麼改](references/sentence_fixes.md)。

中文稿常見的毛病是太碎、壓太緊，不一定是句子太長。沒有量過之前，不要先下令「把長句拆短」。

## 2. 考讀者

1. 收集已知的壞句子：作者卡過的，或自己從稿裡挑三句以上。
2. 派一位沒看過的讀者，用 [讀者問法](references/reader_prompt.md) 讀含有這些句子的版本，**不告訴他哪裡有問題**。
3. 抓到大部分才用這套問法往下審。抓不到就改問法再考。

## 3. 分面向審，一人只看一種

| 面向 | 問什麼 | 用誰 |
|---|---|---|
| 外行讀者 | 不查、不回頭翻、不往後看，知不知道這句在說什麼 | 沒看過稿的子代理，照讀者問法 |
| 名詞 | 自創的詞第一次出現有沒有白話說明；有沒有標準說法可換；同一個東西有沒有解釋好幾次 | 可與外行讀者分開派 |
| 審稿人 | 主張有沒有超過證據；摘要、結果、結論是否一致；別人能不能照做 | 沒看過稿的子代理，只給 PDF |
| 數字、公式、圖表 | 從原始結果重算；公式符號有沒有定義、有沒有用到；圖一眼看得懂嗎，柱子高代表什麼；內文有沒有把圖重唸一遍 | 自己跑程式加一位讀者 |
| 文獻 | 凡是寫「已有研究」「過去發現」的句子，當下有沒有標引用，前言也要標；作者、年份、發表處對不對；引用的話是不是那篇真的說的 | 上網逐筆查 |
| 中英對照 | 數字、主張強度、章節是否一致；英文正文有沒有殘留中文 | 程式比數字，加一位雙語讀者 |

- 子代理只拿到自己需要的材料，不給結論與別人的意見。
- **每份報告全文存檔，把路徑交給改稿的人。** 只轉述摘要會漏掉逐句建議。
- 依稿件風險選面向，不必每次全跑。初稿通常先跑外行讀者與名詞。

## 4. 分級再改

- **必改**：事實錯、前後矛盾、數字錯、會讀錯、會停住。外行讀者卡住的句子算必改，不能降為「風格建議」。
- **可改**：真的更順才採。不採的寫一句理由。
- **不採**：要求加段落、公式、圖表、實驗的，記在紀錄裡，不進稿。

逐條記下：原句、改後、採或不採。

## 5. 改

照 [句子怎麼改](references/sentence_fixes.md)。改完：

1. 程式比對改前改後的數字、公式、引用標號。
2. 換**另一位**沒看過的讀者，用同一套問法再讀一次。同一人會記得答案。
3. 重轉 PDF，逐頁看版面。
4. 另一個語言版本同步。

最多兩輪。還有很多會卡的地方，表示是結構問題，回到大綱找作者談。

## 6. 作者讀一頁

最後一關 AI 取代不了。挑**最可能卡的一頁**給作者，不要整份丟過去。作者說怪怪的，就算講不出原因也先當真。

作者抓到的新毛病，回頭在整份稿和另一篇裡找同類的一起改，不要等他一句一句抓。

## 回報

給作者的回報只寫：改前改後各一兩句對照、還剩什麼沒把握、要他看哪一頁。不列審了幾輪、派了幾個人。

## 不要做

- 用「通順、沒有必改」當作完成證據，卻沒考過讀者。
- 把作者卡住的句子解釋給他聽，卻沒有改稿。
- 每次出現都重新解釋同一個詞。完整說明一次就好，通常放在方法。
- 為了防審稿人，在正文寫時間線、核對過程或自我辯護。
