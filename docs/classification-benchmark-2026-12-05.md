# Reviewed PRE Classifier Benchmark — 2026-12-05

## Scope and safety

This is a baseline audit of the current resource-intent classifier against the reviewed PRE ledger. It is diagnostic only.

- Repository: `dr-kuronekoGC/rpgmaker-daily-report`
- Main snapshot used: `843cde467b9b93e056819d51a99614516e5047a5`
- PRE ledger: 570 entries; 568 resolved and 2 open.
- Archive join: all 570 PRE IDs matched an Archive entry.
- No production classifier, collection behavior, Slack report, PRE decision, Archive, seen/pending state, or Notion record is changed by this audit.

## Ledger inventory

Human decision labels:

| Decision | Count |
|---|---:|
| not_applicable | 410 |
| confirmed | 112 |
| plugin | 23 |
| exclude | 22 |
| reviewed | 1 |
| unset (open) | 2 |
| **Total** | **570** |

Stored detailed-classification fields:

| Field | Count |
|---|---:|
| classification_status = needs_review | 561 |
| classification_status = reviewed | 4 |
| classification_status = confirmed | 5 |
| confidence = unknown | 481 |
| confidence = low | 41 |
| confidence = medium | 29 |
| confidence = high | 19 |

These are inventory statistics, not measures of accuracy. In particular, `confirmed` can record that a type was identified even when an item was not selected for publication. The detailed taxonomy confidence also does not measure whether a post is worth collecting.

## Historical input coverage

The 570 ledger items all join to an Archive record, but source evidence is incomplete:

| Source-side field | Available entries |
|---|---:|
| title | 570 |
| URL | 570 |
| category | 570 |
| description | 27 |
| source_tags | 25 |
| tags | 27 |
| stored body text | 0 |

The current resource-intent classifier can use title, URL, category, tags, source tags, and description/body text. Most historical entries therefore have only title, URL, and category available for a fresh audit. This limits what can be inferred about historical accuracy. Missing body text must be treated as missing evidence, not evidence that a post was not a resource.

The Archive currently stores a `resource_intent` value for 353 of the 570 matched entries (10 `resource_candidate`, 343 `uncertain`, 217 unset). These are stored historical values, not a fresh re-run of the current classifier.

## Audit-normalizer defects found

The first full-ledger inspection exposed several false signals in the audit-only note normalizer:

1. **Generic “統合” treated as duplicate.** PRE-00570 describes an “統合フレームワーク”; this is not a duplicate/reminder.
2. **Generic “サンプル” treated as preview-only.** PRE-00004 is a real tileset collection that includes samples; PRE-00141 is a music distribution thread that includes samples. PRE-00091 is a developer tool and says it is not an asset, but it is explicitly in scope.
3. **Bare “削除” treated as unavailable.** PRE-00504 says the reference record should not be deleted (`記録は削除せず`); the old pattern interpreted this as a deleted item.
4. **Fetch failure conflated with deleted content.** PRE-00081's original Reddit body was not fetched, but the user had independently confirmed it was a game showcase. A fetch failure should not override separately established context.
5. **Access restrictions conflated with unavailability.** Login/member-only access is not the same as deletion. The item should remain unresolved unless independent evidence is available.

The audit-only normalizer was narrowed and regression tests were added for these cases. The runtime classifier is unchanged.

## Benchmark method

The new `tools/audit_review_corpus_classifier.py` script:

- Joins each PRE with its Archive record.
- Re-runs the current `build_asset_metadata` classifier using source-side fields only.
- Deliberately excludes human review notes, human decisions, PRE IDs, and pre-existing classifier outputs from the classifier input to prevent answer leakage.
- Creates weak reference groups from the audit-only normalizer:
  - positive reference: `include_candidate`, `reassess_paid_policy`
  - negative reference: explicit discussion, showcase, preview, or out-of-scope exclusions
  - unscored/manual: duplicate, unavailable, copyright exception, promotion, ambiguous, or other cases
- Reports disagreement examples and missing/invalid records as a CI artifact.

The weak reference groups are derived from review notes and are not a gold-standard labeled dataset. The resulting matrix is useful for finding cases to inspect, but **must not be presented as precision, recall, or accuracy**.

## Decision gates

1. Inspect the audit artifact and manually adjudicate a representative sample of disagreements.
2. Separate genuine classifier errors from incomplete historical source evidence and exceptions in editorial policy.
3. Build a small, independently verified test set with explicit labels for post purpose, resource availability, and asset taxonomy.
4. Only then calculate precision/recall and decide whether any runtime rule should change.
5. Keep uncertain cases in human review. Do not expand automatic exclusion based on this audit alone.

## Current conclusion

The project has a useful human-reviewed history and a reasonable separation between resource intent and detailed taxonomy, but the available historical inputs are not sufficient to claim a measured accuracy rate. The immediate measurable improvement is to make the audit itself trustworthy, inspect the new full-corpus disagreement artifact, and then build a verified benchmark set. No production behavior change is justified yet.
