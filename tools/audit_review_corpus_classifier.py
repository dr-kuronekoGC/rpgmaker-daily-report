#!/usr/bin/env python3
"""Audit current resource-intent classification against the reviewed PRE corpus.

This is a read-only, shadow audit. It never changes collection, PRE decisions,
archives, seen/pending state, Slack, or Notion.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from asset_metadata import build_asset_metadata  # noqa: E402
from normalize_review_corpus import normalize  # noqa: E402

LEDGER_PATH = ROOT / "data/review/classification_review.json"
ARCHIVE_DIR = ROOT / "data/archive"
OUTPUT_PATH = ROOT / "review_corpus_classifier_audit.json"

# Only source-side fields are passed to the runtime classifier. Human review
# notes, decisions, PRE IDs, and existing classifier outputs are intentionally
# excluded to avoid leaking the expected answer into the prediction.
CLASSIFIER_FIELDS = (
    "title", "url", "category", "source", "source_tags", "tags",
    "description", "body_text", "post_body", "body", "content_text",
    "content", "text", "content_type", "development_info_type",
)

POSITIVE_REFERENCE = {"include_candidate", "reassess_paid_policy"}
NEGATIVE_REFERENCE = {
    "exclude_discussion", "exclude_showcase", "exclude_preview",
    "exclude_out_of_scope",
}


def load_archive_items() -> tuple[dict[str, dict[str, Any]], list[dict[str, Any]]]:
    by_pre_id: dict[str, dict[str, Any]] = {}
    archive_paths: dict[str, str] = {}
    duplicate_records: list[dict[str, Any]] = []
    for path in sorted(ARCHIVE_DIR.glob("*.json")):
        if path.name == "archive_index.json":
            continue
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        records = payload if isinstance(payload, list) else (
            payload.get("items") or payload.get("entries") or []
            if isinstance(payload, dict) else []
        )
        if not isinstance(records, list):
            continue
        for record in records:
            if not isinstance(record, dict) or not record.get("pre_id"):
                continue
            pre_id = str(record["pre_id"])
            if pre_id in by_pre_id:
                duplicate_records.append({
                    "pre_id": pre_id,
                    "first_archive": archive_paths[pre_id],
                    "duplicate_archive": str(path.relative_to(ROOT)),
                    "first_internal_id": by_pre_id[pre_id].get("internal_id"),
                    "duplicate_internal_id": record.get("internal_id"),
                    "title": record.get("title"),
                })
                continue
            by_pre_id[pre_id] = record
            archive_paths[pre_id] = str(path.relative_to(ROOT))
    return by_pre_id, duplicate_records


def reference_group(recommendation: str) -> str:
    if recommendation in POSITIVE_REFERENCE:
        return "positive_reference"
    if recommendation in NEGATIVE_REFERENCE:
        return "negative_reference"
    return "unscored_or_manual"


def reference_context(review: dict[str, Any]) -> tuple[str, list[str], str | None]:
    """Downgrade known weak-reference conflicts without changing historical decisions."""
    normalized = normalize(review)
    group = reference_group(normalized["audit_recommendation"])
    flags: list[str] = []
    reason = None
    url = str(review.get("url") or "")

    # A last-comment URL can still lead to the thread, but the captured title
    # often becomes a date rather than the original topic title. Do not score
    # such records from this weak metadata alone.
    if re.search(r"[?&]do=getLastComment\b", url, re.I):
        group = "unscored_or_manual"
        flags.append("last_comment_redirect")
        reason = "The stored URL opens the last-comment view; the captured title may be a comment date rather than the original thread title."

    # A profile page is not the resource post itself.
    elif re.search(r"/forum/user/\d+(?:-[^/?#]+)?(?:[/?#]|$)", url, re.I):
        group = "unscored_or_manual"
        flags.append("user_profile_url")
        reason = "The stored URL points to a forum user profile, not the resource post."

    # The historical note calls this a game showcase, but the archived source
    # description says an asset pack was released and lists compatible assets.
    # Keep the historical decision intact; do not use this contradictory note
    # as a negative benchmark label.
    if str(review.get("pre_id") or "") == "PRE-00014":
        group = "unscored_or_manual"
        flags.append("reference_conflict")
        reason = "Historical showcase note conflicts with the archived DeviantArt description identifying a released asset pack."

    return group, flags, reason


def classifier_input(record: dict[str, Any]) -> dict[str, Any]:
    return {
        field: record[field]
        for field in CLASSIFIER_FIELDS
        if field in record
    }


def audit_item(review: dict[str, Any], archive: dict[str, Any] | None) -> dict[str, Any]:
    reference = normalize(review)
    group, audit_flags, reference_group_reason = reference_context(review)
    source_record = archive if archive is not None else review
    try:
        predicted = build_asset_metadata(classifier_input(source_record))
        intent = predicted.get("resource_intent", "uncertain")
        confidence = predicted.get("resource_intent_confidence", "unknown")
        evidence = predicted.get("resource_intent_evidence") or []
        error = None
    except Exception as exc:  # keep one malformed legacy record from aborting the audit
        intent, confidence, evidence = "uncertain", "unknown", []
        error = type(exc).__name__

    disagreement = (
        (group == "positive_reference" and intent != "resource_candidate")
        or (group == "negative_reference" and intent == "resource_candidate")
    )
    return {
        "pre_id": review.get("pre_id"),
        "title": review.get("title"),
        "source": review.get("source"),
        "human_decision": review.get("decision"),
        "reference_group": group,
        "reference_recommendation": reference["audit_recommendation"],
        "reference_group_reason": reference_group_reason,
        "audit_flags": audit_flags,
        "archive_description_available": bool(archive and archive.get("description")),
        "predicted_resource_intent": intent,
        "predicted_confidence": confidence,
        "predicted_evidence": evidence,
        "archive_source_available": archive is not None,
        "disagreement": disagreement,
        "error": error,
        "review_note": review.get("review_note"),
    }


def main() -> int:
    try:
        ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[Review corpus audit] Cannot read ledger: {exc}", file=sys.stderr)
        return 2
    reviews = ledger.get("items") if isinstance(ledger, dict) else None
    if not isinstance(reviews, list):
        print("[Review corpus audit] Invalid review ledger", file=sys.stderr)
        return 2

    archive, duplicate_archive_records = load_archive_items()
    results = [
        audit_item(item, archive.get(str(item.get("pre_id"))))
        for item in reviews if isinstance(item, dict)
    ]

    matrix: dict[str, dict[str, int]] = {}
    for row in results:
        group = row["reference_group"]
        intent = row["predicted_resource_intent"]
        matrix.setdefault(group, Counter())[intent] += 1

    duplicate_pre_ids = {
        str(row.get("pre_id"))
        for row in duplicate_archive_records
        if row.get("pre_id")
    }
    for row in results:
        if str(row.get("pre_id")) in duplicate_pre_ids:
            row["audit_flags"] = sorted(set(row.get("audit_flags", []) + ["duplicate_archive_record"]))
    disagreements = [row for row in results if row["disagreement"]]
    errors = [row for row in results if row["error"]]
    audit_flag_counts = Counter(
        flag for row in results for flag in row.get("audit_flags", [])
    )
    source_fields = (
        "title", "url", "category", "description", "source_tags",
        "tags", "body_text", "post_body", "body", "content_text",
    )
    source_field_coverage = {
        field: sum(
            1 for row in results
            if row["archive_source_available"]
            and (
                bool(archive.get(str(row["pre_id"]), {}).get(field))
                or (
                    isinstance(archive.get(str(row["pre_id"]), {}).get(field), list)
                    and bool(archive.get(str(row["pre_id"]), {}).get(field))
                )
            )
        )
        for field in source_fields
    }
    output = {
        "schema_version": 1,
        "audit_only": True,
        "ledger_item_count": len(results),
        "archive_pre_id_count": len(archive),
        "archive_match_count": sum(row["archive_source_available"] for row in results),
        "duplicate_archive_pre_id_count": len(duplicate_archive_records),
        "duplicate_archive_pre_ids": duplicate_archive_records,
        "archive_source_field_coverage": source_field_coverage,
        "reference_method": (
            "Weak reference labels are derived from human review notes by the "
            "audit-only normalizer. They are not a gold-standard dataset; "
            "positive/negative groups exclude ambiguous, unavailable, duplicate, "
            "rights-exception, and promotion cases."
        ),
        "prediction_reference_matrix": {
            key: dict(value) for key, value in sorted(matrix.items())
        },
        "audit_flag_counts": dict(sorted(audit_flag_counts.items())),
        "reference_overrides_are_audit_only": True,
        "disagreement_count": len(disagreements),
        "error_count": len(errors),
        "disagreements": disagreements,
        "errors": errors,
        "items": results,
        "safety_note": (
            "No production classifier, collection behavior, PRE decision, archive, "
            "seen/pending state, Slack message, or Notion page was changed."
        ),
    }
    OUTPUT_PATH.write_text(
        json.dumps(output, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"[Review corpus audit] PRE items: {len(results)}")
    print(f"[Review corpus audit] Archive matches: {output['archive_match_count']}")
    print(f"[Review corpus audit] Weak-reference matrix: {output['prediction_reference_matrix']}")
    print(f"[Review corpus audit] Disagreements: {len(disagreements)}")
    print(f"[Review corpus audit] Errors: {len(errors)}")
    print("[Review corpus audit] Audit only; production data and decisions unchanged.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
