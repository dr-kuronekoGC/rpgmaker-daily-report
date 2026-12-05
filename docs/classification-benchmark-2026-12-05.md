# Reviewed PRE Classifier Benchmark — 2026-12-05

## Scope and safety

This is a baseline audit of the current resource-intent classifier against the reviewed PRE ledger. It is diagnostic only.

- Repository: `dr-kuronekoGC/rpgmaker-daily-report`
- Main snapshot used: `393fa1caf0c73245c107d70ea109d96df4d8f85f` (same data tree as `843cde467b9b93e056819d51a99614516e5047a5`; the intervening add/remove commits leave no net file change)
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

## First full-corpus CI audit result

Classification Audit run #374 completed successfully on branch `audit/review-corpus-benchmark-20261205`.

- PRE items audited: 570.
- Archive matches: 570 / 570.
- Classifier execution errors: 0.
- Recomputed resource-intent output: `resource_candidate` 197, `not_resource` 165, `uncertain` 208.
- Weak reference groups: positive 136, negative 97, unscored/manual 337.
- Disagreements against the weak reference groups: 116.

| Weak reference group | resource_candidate | not_resource | uncertain |
|---|---:|---:|---:|
| Positive reference (136) | 68 | 2 | 66 |
| Negative reference (97) | 48 | 16 | 33 |
| Unscored/manual (337) | 81 | 147 | 109 |

This table is **not an accuracy table**. It indicates where the current classifier and the note-derived audit labels disagree. The 116 disagreements require source-level adjudication; they are not 116 proven classifier errors.

### What the disagreements suggest

- **Potential over-candidate pattern:** 27 of the negative-reference disagreements are Reddit items. Several have broad generated categories such as `Redditプラグイン` or `Redditグラフィック素材`, while their titles are questions, discussions, or game showcases. Examples include PRE-00002 (“Hoverable Tool Tips!!!”) and PRE-00043 (“random particle effect script?”). The classifier can see a generic keyword such as `tool` or `script` without seeing the missing post body. These are good candidates for a targeted guard review, but the source text must be checked before changing runtime rules.
- **Potential under-candidate pattern:** many positive-reference disagreements are Italian plugin posts from Rpg2S IT (27) and RPG Maker RU (17). The current classifier returns `uncertain` for many of them because the title/category alone does not provide enough explicit release evidence. This may be a source-language vocabulary gap, but missing body text is a competing explanation. Do not simply add broad Italian/Russian keywords.
- **Conflicting evidence example:** PRE-00014's human note says it is a game introduction, while the archived DeviantArt description says “I released another asset pack” and lists RPG Maker-compatible asset formats and download destinations. This is not safe to resolve automatically; the original page and prior human decision need rechecking.
- **Positive example:** PRE-00570 is correctly returned as `resource_candidate` with medium confidence from the plugin title/category evidence. Its WIP status and not-yet-released state remain separate editorial facts.

### Archive duplicate found

The Archive contains PRE-00526 twice in `data/archive/2026-10.json`. Both rows have the same internal ID, title, and plugin category, but slightly different URL slugs. The audit keeps the first row and reports the duplicate; it does not alter or merge Archive data. This should be checked as a separate data-integrity item before any future corpus-wide migration.

## Decision gates

1. Inspect the audit artifact and manually adjudicate a representative sample of disagreements.
2. Separate genuine classifier errors from incomplete historical source evidence and exceptions in editorial policy.
3. Build a small, independently verified test set with explicit labels for post purpose, resource availability, and asset taxonomy.
4. Only then calculate precision/recall and decide whether any runtime rule should change.
5. Keep uncertain cases in human review. Do not expand automatic exclusion based on this audit alone.

## Current conclusion

The project has a useful human-reviewed history and a reasonable separation between resource intent and detailed taxonomy, but the available historical inputs are not sufficient to claim a measured accuracy rate. The immediate measurable improvement is to make the audit itself trustworthy, inspect the new full-corpus disagreement artifact, and then build a verified benchmark set. No production behavior change is justified yet.
