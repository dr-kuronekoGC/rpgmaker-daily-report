# Reviewed PRE Classifier Benchmark — 2026-12-07

## Scope and safety

This is a read-only shadow audit of the current resource-intent classifier against the latest reviewed PRE ledger.

- Repository: `dr-kuronekoGC/rpgmaker-daily-report`
- Main snapshot: `14d5de6d7e1038efa0a4e0c5b83869861308dfa4`
- PRE ledger: 572 entries; 568 resolved and 4 open.
- Open entries: PRE-00565, PRE-00568, PRE-00571, PRE-00572.
- No production classifier, collector, Slack report, PRE decision, Archive, seen/pending state, or Notion record is changed by this audit.

## Method corrections

The first 570-item audit used weak reference groups derived from historical review notes. Before comparing the refreshed corpus, three known reference problems are explicitly withheld from positive/negative scoring:

- PRE-00014: the historical note calls the post a game showcase, but the archived DeviantArt description identifies a released asset pack.
- PRE-00237: the saved URL is a forum `do=getLastComment` redirect rather than the underlying post.
- PRE-00429: the saved URL is a user profile rather than a content post.

These are audit-only reference corrections. Historical decisions and PRE records are not rewritten. The audit also flags PRE-00526's duplicate Archive row without changing the Archive.

## Refreshed run

**Status: pending CI execution on the refreshed PR head.**

The next successful Classification Audit run will populate the following from its uploaded `reviewed-pre-classifier-audit` artifact:

- PRE records audited and Archive matches
- duplicate Archive rows and unmatched PRE IDs
- source-field coverage
- current classifier output distribution
- weak-reference group matrix and disagreement count
- audit-only flags and classifier execution errors

The weak-reference matrix is not a gold-standard evaluation. Disagreements are review leads, not proven classifier errors, and must not be described as precision, recall, or accuracy.

## Earlier 570-item baseline (2026-12-05)

- Classifier output: `resource_candidate` 197, `not_resource` 165, `uncertain` 208.
- Weak-reference disagreements: 116.
- These figures are retained only as the previous snapshot and must not be conflated with the refreshed 572-item result.

## Decision gate

Do not change runtime classification rules based only on this audit. Inspect representative source pages, build a small independently verified test set, and keep uncertain cases in human review. Any production classifier changes must be proposed in a separate PR.
