#!/usr/bin/env python3
"""Fetch one explicitly selected PRE item for an audit-only body check.

Unlike the batch historical audit, this targeted path may inspect an open
review item. It never writes to the review ledger or runtime classification.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from fetch_historical_review_bodies import USER_AGENT, fetch_item

LEDGER_PATH = Path("data/review/classification_review.json")
OUTPUT_PATH = Path("historical_review_bodies.json")


def find_target(ledger: dict, pre_id: str) -> dict:
    if not re.fullmatch(r"PRE-\d{5}", pre_id):
        raise ValueError("PRE ID must use the exact format PRE-00000")
    matches = [
        item for item in ledger.get("items", [])
        if isinstance(item, dict) and item.get("pre_id") == pre_id
    ]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one {pre_id} in the review ledger; found {len(matches)}")
    return matches[0]


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python tools/audit_single_pre_item.py PRE-00593", file=sys.stderr)
        return 2
    pre_id = sys.argv[1].strip()
    try:
        ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
        item = find_target(ledger, pre_id)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"[Targeted body audit] {exc}", file=sys.stderr)
        return 2

    import requests

    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT})
    record = fetch_item(session, item)
    counts = {record["retrieval_status"]: 1}
    output = {
        "schema_version": 1,
        "audit_only": True,
        "targeted": True,
        "source_ledger": str(LEDGER_PATH),
        "requested_item_count": 1,
        "retrieval_counts": counts,
        "note": (
            "Explicit single-item public-page retrieval. Open status is permitted only "
            "because this PRE ID was explicitly selected. No review decision, ledger, "
            "archive, or runtime classification is changed."
        ),
        "items": [record],
    }
    OUTPUT_PATH.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"[Targeted body audit] {pre_id} {record['retrieval_status']} "
        f"{record.get('http_status') or ''}; wrote {OUTPUT_PATH}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
