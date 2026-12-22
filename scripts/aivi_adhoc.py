"""一次性 AI 可見度量測：對題組逐題詢問四引擎，保存完整回答。不寫資料庫、不寄信。"""
from __future__ import annotations

import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import geo_audit  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PROMPTS = ROOT / "docs" / "prompts" / "adhoc" / os.environ.get("ADHOC_PROMPTS", "beauty-group-2026-12.json")
OUT = ROOT / "reports" / "geo-audit"
MODELS = {"gemini": getattr(geo_audit, "GEMINI_MODEL", "?"), "claude": "claude-haiku-4-5-20251001",
          "openai": "gpt-4o-mini", "perplexity": "sonar"}


def run_engine(name: str, env_var: str, fn, items: list[dict]) -> list[dict]:
    key = os.environ.get(env_var, "")
    rows = []
    for it in items:
        row = {"engine": name, "model": MODELS.get(name), "id": it["id"], "group": it["group"],
               "lang": it["lang"], "prompt": it["q"], "answer": "", "citations": [], "error": None}
        try:
            text = fn(it["q"], key)
            row["answer"] = str(text)
            row["citations"] = list(getattr(text, "citations", []) or [])
        except Exception as e:  # noqa: BLE001
            row["error"] = str(e)[:300]
        rows.append(row)
        print(f"[{name}] {it['id']} {'ERR' if row['error'] else len(row['answer'])}", flush=True)
        time.sleep(1)
    return rows


def main() -> int:
    data = json.loads(PROMPTS.read_text(encoding="utf-8"))
    items = [dict(it, group=g) for g in ("A", "B") for it in data.get(g, [])]
    active = [(n, ev, fn) for n, (ev, fn) in geo_audit.ENGINES.items() if os.environ.get(ev)]
    if not active:
        print("ERROR: no engine key", file=sys.stderr)
        return 2
    with ThreadPoolExecutor(max_workers=len(active)) as ex:
        results = [r for rows in ex.map(lambda a: run_engine(*a, items), active) for r in rows]
    OUT.mkdir(parents=True, exist_ok=True)
    ts = datetime.now(timezone.utc)
    out = OUT / f"adhoc-{ts.strftime('%Y%m%d-%H%M%S')}.json"
    out.write_text(json.dumps({"timestamp": ts.isoformat(), "prompts_file": PROMPTS.name,
                               "engines": [a[0] for a in active], "models": MODELS, "results": results},
                              ensure_ascii=False, indent=1), encoding="utf-8")
    ok = sum(1 for r in results if r["answer"])
    print(f"saved {out} ok={ok}/{len(results)}")
    return 0 if ok else 3


if __name__ == "__main__":
    sys.exit(main())
