# brand/ — Symcio 品牌治理 SSoT

給設計師、外部合作者與任何要產出 Symcio 素材的人。

## 這裡是什麼

| 檔案 | 角色 | 可否手改 |
| --- | --- | --- |
| `kernel.md` | **正本**。品牌定位、文案聲音、法務紅線、色彩與字體規則 | 只有 owner |
| `tokens.json` | 機器可讀的設計 token（色彩、字體、間距、圓角） | 只有 owner |
| `build.py` | 從 `tokens.json` 產生衍生檔 | — |
| `tokens.css` | **自動產生**。CSS 自訂屬性，light + dark | 不可手改 |
| `../web/landing/lib/brand-tokens.ts` | **自動產生**。Tailwind 色彩／字族／圓角 | 不可手改 |
| `adapters/*.md` | 各 AI 平台的轉接指令 | 可提 PR |

## 要產出素材時

1. 貼 `kernel.md` 裡的 `KERNEL BLOCK` 整段
2. 貼對應的 `adapters/<平台>.md`
3. 開頭宣告用 FRAME A（對外品類 AVI）或 FRAME B（投資人治理論述）— 不可混用

## 改動流程

```
kernel.md  →  tokens.json  →  python3 brand/build.py  →  commit
```

順序不可顛倒。Adapter 只能**增加**限制，永遠不得放寬 Kernel 的參數。
設計檔裡出現不在 token 內的 hex 就是缺陷。

## 平台角色（別搞錯）

| 平台 | 角色 |
| --- | --- |
| ChatGPT | 文案與案例生產 |
| Gemini | 長文件分析 |
| Perplexity | **量測端**，不是生產端 |
| Canva | 非設計師日常素材（Brand Kit） |
| Adobe | 印刷級與向量完稿 |
| Meta | 散佈，不創作；關閉 Advantage+ enhancements |
| Muse 等影音 | 氛圍素材，畫面內不得有文字或 logo |
| Figma | **強制同步層** |
| Recraft | 真向量 SVG 圖示 |
| Gamma | 快速草稿，正式版回 Figma |

## 已知缺口（v0.2.0）

| 缺口 | 影響 | 下一步 |
| --- | --- | --- |
| `web/landing` 內硬寫 hex 約 100+ 處（`#1A2E22` 18、`#E5E2D9` 15、`#6B7B6F` 9、`#F7F6F3` 8，另有舊深色／萊姆主題殘留 `#0a0a0a`、`#2dd4a0`、`#378ADD`、`#fbbf24`） | 改 `tailwind.config.ts` 不會動到它們，站上會是半套配色 | 逐檔換成 token class，需視覺檢查後分批 PR |
| 元件層標題仍用 `font-sans` | Kernel 規定標題為襯線 | 加 `font-serif`，逐頁檢查 |
| `card` 圓角 12px → 4px | 卡片外觀會有可見變化 | 部署前視覺檢查 |
| `symcio.tw/brand` 公開頁未部署 | AI 引擎抓不到 Kernel，少掉 AI 可見度那層價值 | 按 CLAUDE.md §9.2 放 `sall911/symcio` repo |
| `docs/POSITIONING.md` 的「Bloomberg 資料整合」 | 違反 Kernel COMPARATOR RULE，DD 會要求出示授權 | owner 確認是否持有授權，否則改寫 |

## 限制聲明

品牌與設計規範，不構成任何認證、保證、評價或財務建議。
