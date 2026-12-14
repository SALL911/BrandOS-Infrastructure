#!/usr/bin/env python3
"""驗證 04_content_calendar.json 是否符合 CLAUDE.md §4/§5 規範（僅用標準庫）。

用法：python3 validate_calendar.py <calendar.json> [...]
結束碼：0 = 全數通過；1 = 有錯誤（警告不影響結束碼）。
"""
import json
import sys
from collections import Counter
from pathlib import Path

ARCHETYPES = {
    "視覺美學與作品集型",
    "專業避坑與高客單信任型",
    "知識技能與陪伴成長型",
    "人格魅力與生活圈層型",
}
STAGES = {"TOFU_泛流量": 21, "MOFU_深度信任": 6, "BOFU_變現轉換": 3}
FORMATS = {"Reels", "Carousel", "Single_Post_Story"}
REQUIRED_TOP = ["industry", "archetype_primary", "archetype_secondary", "monetization_goal", "schedule"]
REQUIRED_ITEM = ["day", "funnel_stage", "format", "topic_title", "hook_3sec", "core_points", "cta_keyword", "lead_magnet"]

# 法規高風險字（醫療法／食安法／金融廣告／公平法）：命中只警告，需人工確認
RISK_TERMS = ["保證", "根治", "治癒", "療效", "第一名", "最有效", "百分百", "100%", "保本", "穩賺", "零風險", "包過", "必勝"]


def validate(data: dict) -> tuple[list[str], list[str]]:
    errors, warnings = [], []

    for key in REQUIRED_TOP:
        if key not in data:
            errors.append(f"缺少頂層欄位：{key}")
    if errors:
        return errors, warnings

    for key in ("archetype_primary", "archetype_secondary"):
        if data[key] not in ARCHETYPES:
            errors.append(f"{key} 不是四大賽道之一：{data[key]!r}")
    if data["archetype_primary"] == data["archetype_secondary"]:
        errors.append("主賽道與副賽道不得相同")

    schedule = data["schedule"]
    if not isinstance(schedule, list) or len(schedule) != 30:
        errors.append(f"schedule 必須恰好 30 筆，目前 {len(schedule) if isinstance(schedule, list) else type(schedule).__name__}")
        return errors, warnings

    days = [item.get("day") for item in schedule]
    if sorted(d for d in days if isinstance(d, int)) != list(range(1, 31)):
        errors.append("day 必須為 1–30 且不重複")

    for item in schedule:
        tag = f"day {item.get('day', '?')}"
        for key in REQUIRED_ITEM:
            if key not in item:
                errors.append(f"{tag}：缺少欄位 {key}")
        stage, fmt = item.get("funnel_stage"), item.get("format")
        if stage not in STAGES:
            errors.append(f"{tag}：funnel_stage 無效 {stage!r}")
        if fmt not in FORMATS:
            errors.append(f"{tag}：format 無效 {fmt!r}")
        if stage == "TOFU_泛流量":
            if fmt != "Reels":
                errors.append(f"{tag}：TOFU 必須是 Reels")
            if not str(item.get("hook_3sec", "")).strip():
                errors.append(f"{tag}：TOFU 必須有 hook_3sec")
        if stage == "BOFU_變現轉換":
            for key in ("cta_keyword", "lead_magnet"):
                if not str(item.get(key, "")).strip():
                    errors.append(f"{tag}：BOFU 必須有 {key}")
        points = item.get("core_points")
        if not isinstance(points, list) or len([p for p in points if str(p).strip()]) < 3:
            errors.append(f"{tag}：core_points 至少 3 項")

        text = json.dumps(item, ensure_ascii=False)
        hits = [t for t in RISK_TERMS if t in text]
        if hits:
            warnings.append(f"{tag}：法規高風險字 {hits}，請人工確認")

    counts = Counter(item.get("funnel_stage") for item in schedule)
    for stage, expected in STAGES.items():
        if counts.get(stage, 0) != expected:
            errors.append(f"{stage} 應為 {expected} 篇，目前 {counts.get(stage, 0)} 篇（70/20/10 規則）")

    return errors, warnings


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 1
    failed = False
    for path in argv:
        try:
            data = json.loads(Path(path).read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"[FAIL] {path}: 無法讀取或解析 JSON：{exc}")
            failed = True
            continue
        errors, warnings = validate(data)
        for w in warnings:
            print(f"[WARN] {path}: {w}")
        if errors:
            failed = True
            for e in errors:
                print(f"[FAIL] {path}: {e}")
        else:
            print(f"[PASS] {path}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
