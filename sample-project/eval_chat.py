"""ประเมิน orderbot กับชุดแชตตัวอย่างใน data/chats.jsonl

วิธีใช้:
    python3 eval_chat.py            # ทุกแชต
    python3 eval_chat.py --limit 5  # เฉพาะ 5 แชตแรก
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from orderbot.extract import extract_order  # noqa: E402

CHATS_PATH = ROOT / "data" / "chats.jsonl"
RESULTS_DIR = ROOT / "results"
FIELDS = ("items", "province", "paid_claimed", "needs_human")


def load_cases(path=CHATS_PATH):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def _clean_items(items):
    """ทำให้ items เทียบกันได้โดยไม่สนลำดับแถว"""
    cleaned = []
    for item in items or []:
        size = item.get("size")
        if isinstance(size, str):
            size = size.strip() or None
        cleaned.append(
            {
                "sku": str(item.get("sku", "")).strip().upper(),
                "qty": item.get("qty"),
                "size": size,
            }
        )
    return sorted(cleaned, key=lambda it: json.dumps(it, ensure_ascii=False, sort_keys=True))


def _clean_province(value):
    if value is None:
        return None
    return str(value).strip() or None


def score(expected, actual):
    """เทียบค่าที่สกัดได้กับคำตอบที่คาดหวัง คืนเป็น {ชื่อฟิลด์: ถูก/ผิด}"""
    return {
        "items": _clean_items(actual.get("items")) == _clean_items(expected.get("items")),
        "province": _clean_province(actual.get("province"))
        == _clean_province(expected.get("province")),
        "paid_claimed": bool(actual.get("paid_claimed")) == bool(expected.get("paid_claimed")),
        "needs_human": bool(actual.get("needs_human")) == bool(expected.get("needs_human")),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="ประเมินความแม่นยำของ orderbot")
    parser.add_argument("--limit", type=int, default=None, help="ทดสอบเฉพาะ N แชตแรก")
    args = parser.parse_args(argv)

    cases = load_cases()
    if args.limit is not None:
        cases = cases[: max(args.limit, 0)]

    rows = []
    for case in cases:
        actual, error = None, None
        try:
            actual = extract_order(case["chat"])
        except Exception as exc:  # เรียกโมเดลพลาด = ข้อนั้นตอบผิด
            error = f"{type(exc).__name__}: {exc}"

        if error is None and isinstance(actual, dict):
            marks = score(case.get("expected", {}), actual)
        else:
            error = error or "ผลลัพธ์ไม่ใช่ JSON object"
            marks = {field: False for field in FIELDS}

        rows.append(
            {
                "id": case["id"],
                "chat": case["chat"],
                "expected": case.get("expected"),
                "actual": actual,
                "error": error,
                "fields": marks,
                "passed": all(marks.values()),
            }
        )

    n = len(rows)
    hits = {field: sum(row["fields"][field] for row in rows) for field in FIELDS}
    checks = n * len(FIELDS)
    correct = sum(hits.values())
    overall = correct / checks * 100 if checks else 0.0
    passed = sum(row["passed"] for row in rows)

    # ---- ตารางสรุป --------------------------------------------------------
    header = f"{'id':<5} " + " ".join(f"{field:<13}" for field in FIELDS) + " result"
    print(header)
    print("-" * len(header))
    for row in rows:
        cells = " ".join(("PASS" if row["fields"][field] else "FAIL").ljust(13) for field in FIELDS)
        if row["passed"]:
            result = "ok"
        elif row["error"]:
            result = f"error: {row['error']}"
        else:
            result = "wrong"
        print(f"{row['id']:<5} {cells} {result}")

    print()
    print(f"cases: {n}  (all 4 fields correct: {passed}/{n})")
    for field in FIELDS:
        pct = hits[field] / n * 100 if n else 0.0
        print(f"  {field:<13}: {hits[field]}/{n}  ({pct:.1f}%)")
    print(f"overall accuracy: {overall:.1f}%  ({correct}/{checks} field checks)")

    # ---- บันทึกผลเป็น JSON ------------------------------------------------
    RESULTS_DIR.mkdir(exist_ok=True)
    now = datetime.now()
    out_path = RESULTS_DIR / f"eval-{now.strftime('%Y%m%d-%H%M%S')}.json"
    payload = {
        "timestamp": now.isoformat(timespec="seconds"),
        "cases": n,
        "cases_passed": passed,
        "overall_accuracy_pct": round(overall, 2),
        "per_field": {
            field: {
                "correct": hits[field],
                "total": n,
                "accuracy_pct": round(hits[field] / n * 100, 2) if n else 0.0,
            }
            for field in FIELDS
        },
        "rows": rows,
    }
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"saved: {out_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
