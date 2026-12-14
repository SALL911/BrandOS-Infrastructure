#!/usr/bin/env python3
"""把 04_content_calendar.json 匯出成 CSV（Excel / Google Sheets）或 Notion 匯入格式。

用法：
  python3 export_calendar.py <calendar.json> --format csv     [--start 2026-12-15] [--out path]
  python3 export_calendar.py <calendar.json> --format notion  [--start 2026-12-15] [--out path]

- csv：UTF-8-SIG（Excel 直接開不亂碼），可直接用 Notion「Import → CSV」建資料庫。
- notion：Notion API `pages.create` 的 properties payload 陣列（供 Make/n8n/notion_sync 逐筆 POST）。
  欄位：Name(title)、Day(number)、Publish Date(date)、Funnel Stage(select)、Format(select)、
        Hook(rich_text)、Core Points(rich_text)、CTA Keyword(rich_text)、Lead Magnet(rich_text)、Status(select)
只用標準庫，不呼叫任何外部 API；寫入 Notion 由下游流程處理（token 走 secrets.NOTION_API_KEY）。
"""
import argparse
import csv
import json
import sys
from datetime import date, timedelta
from pathlib import Path

CSV_FIELDS = [
    "day", "publish_date", "funnel_stage", "format", "topic_title",
    "hook_3sec", "core_points", "cta_keyword", "lead_magnet",
    "industry", "archetype_primary", "monetization_goal", "status",
]


def publish_date(start: date | None, day: int) -> str:
    return (start + timedelta(days=day - 1)).isoformat() if start else ""


def to_rows(data: dict, start: date | None) -> list[dict]:
    rows = []
    for item in sorted(data["schedule"], key=lambda x: x["day"]):
        rows.append({
            "day": item["day"],
            "publish_date": publish_date(start, item["day"]),
            "funnel_stage": item["funnel_stage"],
            "format": item["format"],
            "topic_title": item["topic_title"],
            "hook_3sec": item.get("hook_3sec", ""),
            "core_points": "｜".join(item.get("core_points", [])),
            "cta_keyword": item.get("cta_keyword", ""),
            "lead_magnet": item.get("lead_magnet", ""),
            "industry": data["industry"],
            "archetype_primary": data["archetype_primary"],
            "monetization_goal": data["monetization_goal"],
            "status": "Draft",
        })
    return rows


def _text(value: str) -> dict:
    # Notion rich_text 單段上限 2000 字
    return {"rich_text": [{"text": {"content": str(value)[:2000]}}]}


def to_notion(rows: list[dict]) -> list[dict]:
    pages = []
    for r in rows:
        props = {
            "Name": {"title": [{"text": {"content": r["topic_title"][:2000]}}]},
            "Day": {"number": r["day"]},
            "Funnel Stage": {"select": {"name": r["funnel_stage"]}},
            "Format": {"select": {"name": r["format"]}},
            "Hook": _text(r["hook_3sec"]),
            "Core Points": _text(r["core_points"]),
            "CTA Keyword": _text(r["cta_keyword"]),
            "Lead Magnet": _text(r["lead_magnet"]),
            "Status": {"select": {"name": r["status"]}},
        }
        if r["publish_date"]:
            props["Publish Date"] = {"date": {"start": r["publish_date"]}}
        pages.append({"properties": props})
    return pages


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("calendar")
    ap.add_argument("--format", choices=["csv", "notion"], required=True)
    ap.add_argument("--start", help="第 1 天發文日期 YYYY-MM-DD（選填）")
    ap.add_argument("--out", help="輸出路徑（預設與輸入同資料夾）")
    args = ap.parse_args()

    src = Path(args.calendar)
    data = json.loads(src.read_text(encoding="utf-8-sig"))
    start = date.fromisoformat(args.start) if args.start else None
    rows = to_rows(data, start)

    if args.format == "csv":
        out = Path(args.out) if args.out else src.with_name("04_content_calendar.csv")
        with out.open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
            writer.writeheader()
            writer.writerows(rows)
    else:
        out = Path(args.out) if args.out else src.with_name("04_content_calendar.notion.json")
        out.write_text(json.dumps(to_notion(rows), ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"[OK] {len(rows)} 筆 → {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
