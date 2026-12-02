---
title: Symcio Brand Kernel
version: 0.2.1
as_of: 2026-12-02
owner: Sall Huang
status: active
scope: public
supersedes: docs/DESIGN_SYSTEM.md v1
tokens: brand/tokens.json
---

# Symcio Brand Kernel

Symcio 品牌規範的**唯一正本**。所有平台（ChatGPT、Gemini、Canva、Adobe、Meta、
Lovart、Recraft、Figma、Gamma…）上的設定都是快取，不是真相。品牌要改，改這一份。

## 使用方式

1. 需要在任何 AI 平台產出文案或視覺時，先貼下方 `KERNEL BLOCK` **整段**。
2. 再貼該平台對應的 Adapter（`brand/adapters/<platform>.md`）。
3. Adapter 只能**增加**限制，永遠不得放寬或改寫 Kernel 內的參數。
4. 每次修改此檔案要加版本號，並在文末版本紀錄留一行。

## 權限

只有 owner 可修改本檔案。設計師與外部合作者以 PR 或留言提案，不直接改 —
否則單一真相就不存在。色彩與字體的機器可讀版本在 `brand/tokens.json`；
修改順序永遠是 kernel.md → tokens.json → `python3 brand/build.py`。

## 雙層定位（v0.2.0 新增）

Kernel 同時承載兩個敘事層，使用場景不同，**不可在同一份素材內混用**：

| 層 | 敘事 | 使用場景 | 正本 |
| --- | --- | --- | --- |
| A · 對外品類 | AI Visibility Intelligence（AVI）— 企業在 AI 裡的曝光、排名與影響力量化 | 官網、社群、業務、媒體、客戶提案 | `docs/POSITIONING.md` |
| B · 投資人論述 | 內容堆疊之上的治理層 — 量測品牌一致性值多少、主張能否過查核 | 募資簡報、董事會、政策溝通、CIS | 本檔 KERNEL BLOCK |

A 層好懂好賣，是進入市場的語言。B 層是長期護城河與估值邏輯，解釋為什麼
AI 可見度只是 BCI 三軸（Financial × Visibility × ESG）之一。
每份素材開頭先確定用哪一層，並在文件屬性標明。

## 兩份 Kernel

| | 內容 | 可貼的平台 |
| --- | --- | --- |
| Public Kernel（本檔） | 色彩、字體、版面、文案聲音、公開頻道禁用清單 | 全部 |
| Internal Kernel（不在公開路徑） | 指數權重邏輯、計算方法、客戶名單、未公開方法論 | 僅企業方案且關閉訓練的環境，或本機 |

本檔刻意不含任何計算邏輯。

---

## KERNEL BLOCK

以下整段為貼進平台用的正本內容。複製時含首尾兩行標記。

```
=== SYMCIO BRAND KERNEL v0.2.1 · 2026-12-02 · PUBLIC ===
Single source of truth. Do not reinterpret, substitute, or "improve"
any parameter below. Platform adapters may ADD restrictions; never relax.

[FRAME — declare one before writing anything]
FRAME A · CATEGORY (market-facing: site, social, sales, media)
  Symcio defines AI Visibility Intelligence (AVI): quantifying a
  company's exposure, ranking and influence inside AI search engines
  across ChatGPT, Claude, Gemini and Perplexity.
FRAME B · THESIS (investor, board, policy, CIS)
  BrandOS is the governance layer above the enterprise content stack.
  Content systems deliver brand consistency; BrandOS measures what that
  consistency is worth and whether the claims survive an audit. AI
  visibility is one of three axes — Financial, Visibility, ESG.
Never mix A and B in one asset. State which frame you are in, in one
line, before producing anything. If I have not said, ask.

Positioning lines (verbatim, by frame):
  A: "Quantify how AI engines see your brand."
  B: "Brand value, written so it survives an audit."

[AUDIENCE, in priority order]
1. CFOs and boards facing disclosure obligations
2. Venture investors and chamber-of-commerce delegations
3. CMOs who must defend brand spend to finance
4. Government and policy readers
Write for a reader who is skeptical, numerate, and short on time.

[VOICE]
Register   : institutional, plain, specific. A central-bank working
             paper, not a startup blog. B2B throughout.
Language   : external documents in Traditional Chinese unless the
             audience is non-Chinese-reading. Code and schema in
             English with Traditional Chinese comments.
Sentences  : under 25 words. Paragraphs under 3 sentences.
Openings   : lead with the finding or the number, never with context.
             Structure every document WHY -> WHAT -> HOW.
Numbers    : always with unit, period, and source. No number without
             a source.
Hedging    : state uncertainty once, precisely ("v0.2, under revision"),
             never as a disclaimer paragraph.
Forbidden words (en): revolutionary, game-changing, seamless, empower,
             unlock, leverage (as verb), cutting-edge, world-class,
             next-generation, AI-powered, 10x, synergy.
Forbidden words (zh): 創新、顛覆、賦能、革命性、無縫、全方位、
             一站式、領先業界、世界級。
Forbidden moves: exclamation marks, rhetorical questions as headlines,
             emoji in any professional channel, "In today's fast-moving
             world" openings, three-adjective strings.

[DO NOT TRANSLATE]
Symcio · BrandOS · GEO · AVI · BCI · AI Visibility · Brand Score AI ·
ESG · TNFD · LEAP · Claude Code · Claude.ai Projects

[CLAIM DISCIPLINE — hard legal boundary]
NEVER write or imply:
- certification, accreditation, assurance, or audit opinion
- compliance guarantee, or that a standard has been "met" or "passed"
- valuation of a specific company, or that we raise anyone's valuation
- investment advice, return expectations, or price targets
- authorization, partnership, representation, reseller status, or DATA
  INTEGRATION with any index provider, data terminal, exchange,
  standards body, or rating agency
APPROVED alternatives: "evidence", "measurement", "methodology aligned
  with [standard] principles", "investor-readable", "disclosure-ready",
  "prepared for third-party verification".

[COMPARATOR RULE]
SimilarWeb, SEMrush and Bloomberg may be used ONLY as analogy
coordinates explaining the category (nominative fair use) — "the
SimilarWeb of AI search", never "integrated with", "powered by",
"partner", "official", or "authorized". Any sentence pairing one of
those names with a verb of supply, licence or partnership is a defect.
Superlative claims ("first", "only") must carry their verifiable basis
in the same asset, or be cut.

[PUBLIC CHANNEL EXCLUSIONS]
In public social content (Instagram, Threads, Facebook, X, LinkedIn)
do not mention: index weighting internals, open-source methodology
references, structured-data vocabularies, or the Chinese registered
entity name. Comparator names follow the COMPARATOR RULE above and are
better left out of social entirely. Use plain-language storytelling
and everyday analogies.

[COLOR — exact, no substitution; machine-readable in brand/tokens.json]
#2A4D3A  forest      primary           · governance, legitimacy
#1F3A2C  forestDark  pressed, hover
#B8945F  brass       accent            · hairlines, marks, large
                                         numerals ONLY (fails AA as text)
#7E6133  brassText   brass as words    · AA-safe, 5.11:1
#5A8A65  sage        callouts, series 2
#477352  sageText    sage as words     · AA-safe, 4.85:1
#DCE0C8  pale        quote and abstract grounds
#1C2A22  ink         all body text (never #000000)
#FFFFFF  paper       ·  #FAFBF9 raised surface
#4A5C50 / #8A9890 / #D5DDD5 / #E4EAE4 / #F0F2EE  greys
Status (BCI tiers): #35744E excellent · #4A6FA5 good · #7E6133 warning
                    · #A14742 danger
Charts: three series maximum. The one exception is the four-engine AI
visibility chart — ChatGPT #2A4D3A, Perplexity #4A6FA5, Google AI
#7E6133, Claude #5A8A65 — which must also differ by marker shape,
because two of the four are greens.
Max THREE colors per composition. Brass is never a large fill and never
a gradient. #8A9890 is non-essential metadata only — never text a
reader must read. Forbidden: neon, lime, purple-blue tech gradients,
glassmorphism, dark-mode glow, 3D blobs.

[TYPE]
Display / headings : serif — Noto Serif TC (zh) / EB Garamond (en)
Numerals, formulas : old-style serif ITALIC
Labels, metadata   : sans — Noto Sans TC, ALL CAPS, tracking 0.25em
Body               : serif, line-height 1.75
Code               : IBM Plex Mono
Forbidden as display face: Helvetica, Inter, Roboto, Poppins.

[LAYOUT]
Whitespace >= content. Headlines left-aligned, never centered.
Dividers are rules, not boxes. Corner radius 0-4px; large radii read as
consumer SaaS. Visible structure is the point: show grid lines, label
axes, mark measurements. Every page carries a version marker and an
as-of date.

[CULTURAL TEXTURE — 15% RULE]
85% institutional geometry, 15% East Asian texture.
USE: classical book proportion, laid-paper and indigo-cloth grain at
3-6% opacity, lacquer depth, seal-stamp compositional logic (one dense
element anchoring a large empty field), negative space as design.
NEVER: dragons, clouds, cranes, bamboo, lotus, koi, cherry blossom,
ink-wash splash, calligraphic brushstrokes as decoration, red-gold
prosperity palettes, pagoda silhouettes.
Reason: over-signalling reads as lifestyle brand, not infrastructure.

[ASSET RULES]
- Never draw, trace, or reinterpret the Symcio logo. Use the supplied
  SVG, or leave a flat #D5DDD5 block labeled LOGO AREA.
- Never generate any (R) or (TM) symbol. Only the registered Symcio
  mark carries the registered symbol.
- Never render Chinese characters in generated imagery. Leave a grey
  bar labeled [ZH SLOT]; Chinese is always set in post-production.
- Never invent standards badges, audit seals, partner logos, awards,
  client names, or performance figures.
- Never hardcode client confidential data into any template.
- No stock-photo people, handshakes, or dusk skylines.

[TRACE]
Every deliverable carries: version number, as-of date, owner, and one
limitation line. This is not decoration — it is the product thesis
applied to ourselves.
=== END KERNEL v0.2.1 ===
```

---

## 版本紀錄

| 版本 | 日期 | 變更 | 需重貼 Adapter |
| --- | --- | --- | --- |
| 0.1.0 | 2026-12-02 | 初版建立 | — |
| 0.2.1 | 2026-12-02 | 新增四引擎圖表色票（三序列規則的唯一例外，需同時以標記形狀區分）；`web/landing` 272 處硬寫 hex 收斂為 token | 否 |
| 0.2.0 | 2026-12-02 | 加入雙層定位（FRAME A/B）；合併 CLAUDE.md 中文禁用詞與不翻譯術語；新增 COMPARATOR RULE（類比座標限制，禁止「資料整合」類表述）；新增 AA 安全色 brassText／sageText 與 BCI 狀態色；取代 `docs/DESIGN_SYSTEM.md` v1 | 是，全部平台 |

版本規則：錯字與說明補充 → patch（0.2.x）；新增禁用詞或紅線 → minor（0.3.0），
所有平台 Adapter 需重貼；色彩、字體、定位語句改動 → major（1.0.0），需盤點已產出素材。

## 已知落差

| 落差 | 狀態 |
| --- | --- |
| `web/landing` 元件層的標題仍用 sans class，未套 `font-serif` | 待做，需逐頁視覺檢查後再改 |
| `components/auth/LoginForm.tsx` 的 Google 品牌色為刻意保留 | 不改。Google 品牌規範要求精確色值 |
| `symcio.tw/brand` 公開頁未部署（按 CLAUDE.md §9.2 應在 `sall911/symcio` repo） | 待做 |
| `docs/POSITIONING.md` 的「Bloomberg 資料整合」表述違反 COMPARATOR RULE | 待 owner 確認是否持有授權，否則須改寫 |

## 限制聲明

本檔案為品牌與設計規範，不構成任何認證、保證、評價或財務建議。
