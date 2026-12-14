# CLAUDE.md - IG 百工百業個人 IP 自動化內容工廠規範

> 模組位置：`ig-ip-factory/`（BrandOS-Infrastructure 子模組）
> 本檔僅作用於本目錄；上層 `CLAUDE.md` 的品牌語氣、禁用詞（創新／顛覆／賦能）、客戶資料不入 repo 等規範仍然適用。

## 0. 執行入口（Claude Code 必讀）
1. 輸入：`【目標行業/職業】` + `【變現目標】`（缺一不開工，先問）。
2. 判定主／副賽道（§3），建立 `outputs/[slug]_[YYYYMMDD]/` 四個檔案（§2）。
3. 產出後必跑驗證，未通過不得交付：
   ```bash
   python3 ig-ip-factory/scripts/validate_calendar.py ig-ip-factory/outputs/[slug]_[YYYYMMDD]/04_content_calendar.json
   ```
4. 使用者要求匯出時：
   ```bash
   python3 ig-ip-factory/scripts/export_calendar.py ig-ip-factory/outputs/[slug]_[YYYYMMDD]/04_content_calendar.json --format csv
   python3 ig-ip-factory/scripts/export_calendar.py ig-ip-factory/outputs/[slug]_[YYYYMMDD]/04_content_calendar.json --format notion
   ```
5. 個別貼文細修可呼叫既有 skills：`ig-reel`（腳本）、`ig-carousel`、`ig-caption`、`ig-story`、`ig-dm`（ManyChat 私訊）、`ig-human`（去 AI 味，交付前必跑）。
6. 真實客戶的個資、成交數據、客戶見證原文不寫入 `outputs/`（改放 `private/` 或 `.env.local` 參照）。

## 1. 專案定位與核心目標
本專案為「Instagram 個人品牌與百工百業 IP 商業架構系統」。
當使用者輸入任何【目標行業/職業】與【變現目標】時，Claude Code 必須自動對標 IG 演算法流量賽道，產出標準化的 IP 定位文件、30 天內容腳本庫，以及可直接串接自動化工具（如 ManyChat、Notion、Make/n8n）的結構化資料檔。

## 2. 標準目錄與檔案輸出架構 (Directory Structure)
每次執行新行業的 IP 拆解時，必須自動在 `outputs/` 下建立對應的專案資料夾，並嚴格遵守以下檔案命名與格式：

```text
outputs/
└── [行業英文或拼音縮寫]_[日期YYYYMMDD]/
    ├── 01_brand_positioning.md    # IP 人設矩陣、主頁四件套 (頭像/Bio/精選/置頂)、視覺規範
    ├── 02_monetization_funnel.md  # 流量變現路徑、ManyChat 私訊關鍵字邏輯、產品階梯設計
    ├── 03_reels_scripts.md        # 30天完整內容腳本（含前3秒鉤子 Hook、分鏡大綱、CTA）
    └── 04_content_calendar.json   # 結構化排程資料（供 Python 腳本匯入 Notion / Google Sheets）
```

資料夾命名：小寫英數 + 底線，例：`dentist_20261214`、`realestate_tpe_20261214`。

## 3. 核心知識庫：IG 四大流量對標賽道 (Traffic Archetypes)
所有行業必須先判定「主賽道」與「副賽道」，再進行內容設計：

1. **視覺美學與作品集型 (Visual & Portfolio)**
   - **關鍵指標**：珍藏數 (Saves)、主頁點擊率 (Profile Visits)。
   - **內容形式**：Before/After 對比、沉浸式製作過程 (ASMR)、高質感圖文輪播 (Carousel)。
   - **適用代表**：藝術家、室內設計師、建築師、美業職人、刺青師、廚師/烘焙師、花藝師、攝影師、老屋改造。

2. **專業避坑與高客單信任型 (Authority & Trust)**
   - **關鍵指標**：私訊轉換率 (DM Conversions)、精選動態停留時間。
   - **內容形式**：行業內幕揭秘、反直覺觀點、白話拆解複雜知識、真實案例復盤 (Case Study)。
   - **適用代表**：醫師、律師、會計師、房仲、理財/保險顧問、心理諮商師、獵頭、企管顧問、SEO/AISEO 專家、專利代理人、二手車商、水電技師。

3. **知識技能與陪伴成長型 (Education & Coaching)**
   - **關鍵指標**：分享數 (Shares)、Reels 完播率 (Watch Time)、留言互動率。
   - **內容形式**：痛點共鳴、3步驟乾貨教學、工具清單、30天挑戰打卡。
   - **適用代表**：AI 工具講師、語言教練、健身教練、營養師、物理治療師、簡報/談判教練、蒙特梭利育兒、寵物訓練師。

4. **人格魅力與生活圈層型 (Lifestyle & Community)**
   - **關鍵指標**：限時動態互動率 (Story Replies)、粉絲黏著度、直播觀看數。
   - **內容形式**：個人價值觀輸出、日常 Vlog、幕後花絮 (BTS)、圈層暗號與幽默吐槽。
   - **適用代表**：企業家/創業者、KOL、音樂家、遊戲玩家、工廠二代/貿易商、私廚/酒吧主理人、潛水/登山/高爾夫教練。

## 4. 內容漏斗與腳本生成規範 (Content Rules)
產出 30 天內容時，必須嚴格遵守 **70 / 20 / 10 流量漏斗比例**：
- **70% 泛流量破圈 (Reels 短影音，21篇)**：低理解門檻、強情緒價值、迷思破解、視覺衝擊。每篇必須包含「0-3秒視覺/聽覺黃金鉤子 (Hook)」。
- **20% 深度信任 (圖文輪播 Carousel / 深度口播，6篇)**：系統化知識拆解、SOP 教學、客戶案例復盤，強化「珍藏」動機。
- **10% 變現轉換 (限時動態互動 / 銷售貼文，3篇)**：客戶見證截圖、日常真實感、痛點直擊 + 明確 CTA（例如：「留言『領取』自動發送檢核表」）。

## 4.1 法規紅線（產出前自檢，`validate_calendar.py` 會掃描高風險字）
- **醫療／醫美**：《醫療法》第 85–86 條限制醫療廣告；不得出現療效保證、「最」「第一」「根治」、未經同意的病患 Before/After。
- **律師／會計師／理財保險**：不得保證勝訴、保證報酬、保本；金融商品須符合金管會廣告規範。
- **食品／保健**：《食安法》第 28 條，不得宣稱醫療效能。
- **見證內容**：客戶截圖須取得書面同意並去識別化；不得捏造見證。
- **ManyChat 自動私訊**：須符合 Meta 平台政策（24 小時訊息視窗、關鍵字觸發須使用者主動留言／私訊）。

## 5. `04_content_calendar.json` 資料結構標準
生成 JSON 檔案時，必須符合以下 Schema（機器可讀版：`schemas/content_calendar.schema.json`），確保下游腳本可直接解析：

```json
{
  "industry": "行業名稱",
  "archetype_primary": "主流量賽道",
  "archetype_secondary": "副流量賽道",
  "monetization_goal": "核心變現目標",
  "schedule": [
    {
      "day": 1,
      "funnel_stage": "TOFU_泛流量 | MOFU_深度信任 | BOFU_變現轉換",
      "format": "Reels | Carousel | Single_Post_Story",
      "topic_title": "貼文/影片主標題",
      "hook_3sec": "前3秒黃金鉤子文案與畫面提示",
      "core_points": ["重點1", "重點2", "重點3"],
      "cta_keyword": "引導留言或私訊的關鍵字",
      "lead_magnet": "對應觸發的免費資源或變現入口"
    }
  ]
}
```

驗證規則（`validate_calendar.py`）：
- `schedule` 恰 30 筆，`day` 為 1–30 不重複。
- TOFU = 21、MOFU = 6、BOFU = 3。
- TOFU 必為 `Reels` 且 `hook_3sec` 非空；BOFU 的 `cta_keyword` 與 `lead_magnet` 非空。
- `core_points` 至少 3 項。
- `archetype_*` 必須是四大賽道之一，主副不得相同。

## 6. 開發與自動化指令 (Commands & Coding Standards)
- 若使用者要求「匯出 CSV」或「轉 Notion 格式」，請在 `scripts/` 目錄下建立 Python 腳本（使用標準庫 `csv` 與 `json`，確保 UTF-8-SIG 編碼以免 Excel 開啟亂碼）。已提供：`scripts/export_calendar.py`。
- 所有產出的中文文案必須符合台灣市場用語習慣（避免生硬的翻譯腔），語氣自然、具網感且符合該職業的專業調性。
