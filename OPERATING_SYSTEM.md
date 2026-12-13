# OPERATING_SYSTEM.md — BrandOS AI 自動化行銷成交系統 v1.0（2026-12-13）
> WHY：單人公司＋多 agent 的瓶頸不是產出，是狀態持久化與審核吞吐。本系統假設「控管者每天失憶」：一切狀態寫在 PIPELINE.md 與 HubSpot，任何新 session 讀檔即可接班。

## 1. 北極星與 KPI（每週五記錄於本檔底部）
新名單數 → 初評交付數 → **POC 報價數（北極星）** → 簽約數。
三層轉換率連續兩週下滑＝回饋迴圈觸發（§6）。

## 2. 每日節奏（週一至週五）
| 時間 | 誰 | 做什麼 |
|---|---|---|
| 10:43 | 排程任務「BrandOS 每日晨會」 | 自動產出：隔夜進件清單＋C 隊列待辦＋今日審核佇列草稿 |
| 11:00–11:40 | Sall | **每日審核窗**：逐項過審核佇列（§4 格式），確認署名與細節後寄出 |
| 12:00–14:00 | Sall（或排程） | 社群發文窗口（既有紀律不變） |
| 17:00 | Sall | 5 分鐘 CRM 快掃：新回覆標旗，丟回明早晨會 |

## 3. 觸發器總表
| 觸發 | 動作 | 位置 |
|---|---|---|
| 每日 10:43（一–五） | 晨會簡報＋審核佇列 | claude.ai 排程任務 |
| baseline 表單進件 | 建 Contact＋（待建）回條與 D+3 nurture | HubSpot workflow |
| 每週/每月 cron | AIVI 週測、BCI 日更、GEO audit、lead-scorer | 本 repo .github/workflows（既有） |
| 任何 session 開工 | 先讀 PIPELINE.md；收工前更新 | 本檔規則 |

## 4. 審核佇列格式（所有 agent 對外產出一律用此格式，嚴禁直接外發）
```
【待審 #n】類型：email/貼文/報價單/報告
收件人：
署名主體：（照 §5 矩陣）
內文：
附件：
紅線檢查：PASS/FAIL（compliance-reviewer 逐條結果）
建議寄送時間：
```

## 5. 署名矩陣（寄出前最後一關）
| 內容 | 署名主體 | 簽名檔 |
|---|---|---|
| AIVI/BCI 量測報告、研究、GBAA 幕僚文件 | Symcio | Sall Huang 黃智詮｜Symcio｜sall@symcio.tw |
| 入門包、baseline、工具服務、Gumroad | BrandOS | Sall Huang｜BrandOS 品牌治理系統（by Symcio）|
| 標準、科目庫對外文件 | GBAA（須理事會核定） | 不得以個人名義代發 |
| 社群貼文、人脈信 | Sall 個人 | 個人口吻，落款可帶 Symcio |
| 法律文件、報價單 | 正確法人名稱；登記完成前註明「以正式契約為準」 | — |

## 6. 回饋迴圈（每週五 16:00 檢查點執行）
1. 三層轉換率寫入本檔底部紀錄區。
2. 寄出信件回覆率＜10%：下週改切入角（寫回 growth-content.md 的教訓區）。
3. **人工修改規則**：Sall 在審核窗改了 agent 草稿的任何措辭 → 當天把修改原因一行寫進該 agent 定義檔「教訓區」。agent 不會自己變聰明，檔案會。
4. 每月第一個週五：KPI vs 年目標（30 客戶／ARR 1,500 萬）缺口檢討。

## 7. 部門編制與控管
| Agent 檔 | 部門 | 產出去向 |
|---|---|---|
| agents/growth-content.md | 獲客內容部 | 審核佇列 |
| agents/sales-pipeline.md | 商機部 | 審核佇列＋HubSpot |
| agents/brand-analyst.md | 交付分析部（既有） | 報告草稿→審核佇列 |
| agents/compliance-reviewer.md | 合規審核部 | 紅線檢查結果（佇列內嵌） |
| 控管者＝symcio-ai-gm skill | 總經理 | 排序 C 隊列、派工、彙報 |
鐵律：agent 只生產草稿與資料，**對外發送永遠經過 §2 的每日審核窗**。

## 8. 待決策（擋在自動化前面的老闆題）
- CLAUDE.md／README 的「台灣第一／唯一／全球第一」與 AI GM 紅線（不寫第一/唯一）及 12/11 定調的「對齊 IDF/EUIPO、台灣少數」衝突。GEO 誘餌 vs 宣稱紀律，須 Sall 裁決後統一全 repo。
- BCI 維度命名不一致：README/llms.txt 用 SCV，Zenodo 摘要用 NCV——對外只能有一套。

## 週紀錄
| 週 | 新名單 | 初評 | POC報價 | 簽約 | 備註 |
|---|---|---|---|---|---|
| 2026-W51 | — | — | — | — | 系統上線週 |
