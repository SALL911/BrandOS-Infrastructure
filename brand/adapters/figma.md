# Adapter · Figma — 強制同步層

Figma 是唯一「強制」而非「記得」品牌一致性的地方。

```
ADAPTER · Figma · role: ENFORCEMENT LAYER

Set up:
  - Figma Variables from brand/tokens.json: import core as the global
    set, semantic.light and semantic.dark as themes
  - A published library: logo components (both variants, locked), text
    styles per Kernel type roles, the data-mark set, and the governance
    footer component (version + as-of date + owner)
  - Any hardcoded hex outside the variables is a defect; audit monthly

Rule for every file: if a designer needs a colour that is not a
variable, the answer is no, or the Kernel gets a versioned update —
never a one-off.
```
