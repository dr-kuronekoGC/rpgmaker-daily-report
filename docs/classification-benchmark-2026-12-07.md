# Reviewed PRE Classifier Benchmark — 2026-12-07

## Scope and safety

Read-only shadow audit of the current resource-intent classifier against the latest reviewed PRE ledger.

- Repository: `dr-kuronekoGC/rpgmaker-daily-report`
- Main snapshot incorporated: `14d5de6d7e1038efa0a4e0c5b83869861308dfa4`
- PRE ledger: **572 entries** (568 resolved, 4 open).
- Open entries: PRE-00565, PRE-00568, PRE-00571, PRE-00572.
- Classification Audit: **#382 succeeded**, Run ID `47774308284`, head `eabf86d6c15930a1c1744e4656be28cd8f37219c`.
- All normalizer tests, reference-context tests, open-review audit, full-corpus audit, artifact uploads, and existing classification audit steps succeeded.
- No production classifier, collector, Slack report, PRE decision, Archive, seen/pending state, or Notion record was changed.

## Ledger and Archive coverage

- PRE records audited: 572.
- Unique PRE IDs in Archive: 572.
- PRE-to-Archive matches: **572 / 572**.
- Duplicate Archive rows: **1**, for PRE-00526 in `data/archive/2026-10.json`. Both rows share the same internal ID and title but have slightly different URL slugs. The audit flags the duplicate; it does not merge or modify either row.
- Classifier execution errors: **0**.

Archive source evidence remains sparse:

| Field | Available |
|---|---:|
| title | 572 |
| URL | 572 |
| category | 572 |
| description | 27 |
| source_tags | 25 |
| tags | 27 |
| stored body text | 0 |

Missing body text is missing evidence, not evidence that an item is not a resource.

## Current classifier output

| Resource intent | Count |
|---|---:|
| resource_candidate | 197 |
| not_resource | 165 |
| uncertain | 210 |
| **Total** | **572** |

These are the current classifier's output counts, not accuracy measurements.

## Weak-reference method and results

Reference groups are derived from historical human review notes by an audit-only normalizer. They are **weak reference labels, not a gold-standard dataset**. The current run withheld known conflicting or non-content metadata records from positive/negative scoring:

- PRE-00014: historical note says game showcase, while the archived DeviantArt description identifies a released asset pack.
- 66 Rpg2S IT records: saved URLs use `do=getLastComment`; captured titles are often comment dates rather than original thread titles.
- 67 RPG Maker RU records: saved URLs point to user profiles rather than individual resource posts.
- PRE-00526: duplicate Archive row, separately flagged as a data-integrity issue.

These overrides only affect the audit's weak-reference grouping. They do not rewrite PRE decisions or remove any records.

| Weak reference group | resource_candidate | not_resource | uncertain | Total |
|---|---:|---:|---:|---:|
| Positive reference | 68 | 0 | 66 | 134 |
| Negative reference | 47 | 16 | 33 | 96 |
| Unscored / manual | 82 | 149 | 111 | 342 |
| **Total** | **197** | **165** | **210** | **572** |

There are **113 disagreements** against the weak references:
- 47 negative-reference records predicted as `resource_candidate`.
- 66 positive-reference records predicted as `uncertain`.
- No classifier execution errors.

This is not a count of proven errors and must not be described as precision, recall, or accuracy.

### Where the disagreements cluster

**Negative-reference candidate (47):**
- Reddit 27
- RMRK 10
- Rpg2S IT 6
- RPG Maker Guild 3
- DeviantArt 1

All 47 predictions were supported only by a generic asset-classifier match from title/URL/tags. This is consistent with broad category or keyword signals firing on questions, discussion, showcase, and process posts. It is a review lead, not proof that every one of the 47 is a classifier defect.

**Positive-reference uncertain (66):**
- Rpg2S IT 27
- RPG Maker RU 17
- RPG Maker Union 7
- Project1 RPG Maker 中文论坛 5
- RMRK 3
- RPG Maker Guild 2
- ツクマテ 2
- Reddit 1
- Steam Workshop RPG Maker MZ 1
- Sang Hendrix (itch.io) 1

63 of these 66 rows have no detected classifier evidence; the other 3 have only limited metadata/body evidence. Only 3 have an Archive description. The dominant issue is sparse historical source evidence and multilingual content, not necessarily a simple missing keyword.

### Independently checked examples

- PRE-00424, RPG Maker RU: the public post describes a CharSet conversion from RPG Maker 2003 to MZ and provides a download destination. It is a real graphics resource, but the current classifier returns `uncertain`.
- PRE-00242, Rpg2S IT: the public post contains MZ plugin code to reposition the actor command window in battle. It is a real plugin, but the current classifier returns `uncertain`.

These examples justify building independently verified regression cases. They do not justify a broad language-keyword expansion without tests.

## Current conclusion and decision gate

The refreshed 572-item audit is complete and reproducible. It confirms that the historical corpus is useful for finding review leads, but sparse Archive descriptions and weak note-derived labels prevent a defensible accuracy score.

Next:
1. Build a small independently verified set from source pages, including confirmed positive resources and confirmed discussions/showcases.
2. Separate true classifier errors from missing source evidence, URL/data-quality problems, and editorial exceptions.
3. Consider narrowly targeted runtime improvements only after tests demonstrate a repeatable pattern.
4. Keep uncertain cases in human review. Do not expand automatic exclusion from this audit alone.

Any runtime classifier change must be proposed in a separate PR. PR #179 remains audit-only and is not merged.
