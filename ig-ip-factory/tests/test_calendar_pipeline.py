"""ig-ip-factory 驗證與匯出腳本測試（pytest 或 python3 -m unittest 皆可）。"""
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

from validate_calendar import validate  # noqa: E402


def make_calendar() -> dict:
    schedule = []
    for day in range(1, 31):
        if day % 10 == 0:
            stage, fmt = "BOFU_變現轉換", "Single_Post_Story"
        elif day % 5 == 0 or day in (3, 13, 23):
            stage, fmt = "MOFU_深度信任", "Carousel"
        else:
            stage, fmt = "TOFU_泛流量", "Reels"
        schedule.append({
            "day": day, "funnel_stage": stage, "format": fmt,
            "topic_title": f"主題 {day}", "hook_3sec": f"鉤子 {day}",
            "core_points": ["a", "b", "c"], "cta_keyword": "領取", "lead_magnet": "檢核表",
        })
    return {
        "industry": "測試行業",
        "archetype_primary": "專業避坑與高客單信任型",
        "archetype_secondary": "知識技能與陪伴成長型",
        "monetization_goal": "1:1 諮詢",
        "schedule": schedule,
    }


class ValidateTest(unittest.TestCase):
    def test_valid_calendar_passes(self):
        errors, _ = validate(make_calendar())
        self.assertEqual(errors, [])

    def test_ratio_violation_fails(self):
        cal = make_calendar()
        cal["schedule"][0]["funnel_stage"] = "MOFU_深度信任"
        cal["schedule"][0]["format"] = "Carousel"
        errors, _ = validate(cal)
        self.assertTrue(any("70/20/10" in e for e in errors))

    def test_tofu_requires_reels_and_hook(self):
        cal = make_calendar()
        cal["schedule"][0]["format"] = "Carousel"
        cal["schedule"][0]["hook_3sec"] = ""
        errors, _ = validate(cal)
        self.assertTrue(any("必須是 Reels" in e for e in errors))
        self.assertTrue(any("hook_3sec" in e for e in errors))

    def test_same_archetype_fails(self):
        cal = make_calendar()
        cal["archetype_secondary"] = cal["archetype_primary"]
        errors, _ = validate(cal)
        self.assertTrue(any("不得相同" in e for e in errors))

    def test_risk_terms_warn(self):
        cal = make_calendar()
        cal["schedule"][1]["topic_title"] = "保證根治"
        errors, warnings = validate(cal)
        self.assertEqual(errors, [])
        self.assertTrue(warnings)


class ExportTest(unittest.TestCase):
    def test_csv_and_notion_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "04_content_calendar.json"
            src.write_text(json.dumps(make_calendar(), ensure_ascii=False), encoding="utf-8")
            for fmt in ("csv", "notion"):
                subprocess.run(
                    [sys.executable, str(SCRIPTS / "export_calendar.py"), str(src), "--format", fmt, "--start", "2026-12-15"],
                    check=True, capture_output=True,
                )
            raw = (Path(tmp) / "04_content_calendar.csv").read_bytes()
            self.assertTrue(raw.startswith(b"\xef\xbb\xbf"))  # UTF-8 BOM
            rows = list(csv.DictReader(raw.decode("utf-8-sig").splitlines()))
            self.assertEqual(len(rows), 30)
            self.assertEqual(rows[29]["publish_date"], "2027-01-13")
            pages = json.loads((Path(tmp) / "04_content_calendar.notion.json").read_text(encoding="utf-8"))
            self.assertEqual(len(pages), 30)
            self.assertEqual(pages[0]["properties"]["Publish Date"]["date"]["start"], "2026-12-15")


if __name__ == "__main__":
    unittest.main()
