# Classification Policy Analysis (review corpus; updated 2026-12-07)

## Current ledger snapshot (2026-12-07)

The current PRE ledger contains **572 entries**: 568 resolved and 4 open (PRE-00565, PRE-00568, PRE-00571, and PRE-00572). The previously cited 106 entries were the initial analysis sample, not the current ledger size.

- Human decision values: `not_applicable` 410, `confirmed` 112, `plugin` 23, `exclude` 22, `reviewed` 1, unset 4.
- Stored detailed-classification status: `needs_review` 563, `reviewed` 4, `confirmed` 5.
- Stored classification confidence: `unknown` 483, `low` 41, `medium` 29, `high` 19.

These are inventory counts, **not precision/recall measurements**. The decision labels are not equivalent to binary resource labels, and detailed taxonomy confidence is not the same as confidence that a post is worth collecting.

The full-corpus audit checks the PRE-to-Archive join for all 572 IDs and reports any unmatched or duplicate records. However, source evidence is sparse: the matched Archive entries contain a description for 27 items, source tags for 25, and tags for 27; no stored body text is present. Most historical items therefore cannot be re-evaluated with the same evidence that may have been available at collection time. The audit must expose missing evidence rather than treat it as negative evidence.

## Findings from the refreshed full-corpus audit (2026-12-07)

Classification Audit #382 succeeded on 572 entries. All 572 PRE IDs matched Archive entries; one duplicate Archive row for PRE-00526 was flagged without changing the data. Classifier output was resource_candidate 197, not_resource 165, and uncertain 210, with zero execution errors.

The weak reference groups were positive 134, negative 96, and unscored/manual 342. The matrix contained 113 disagreements (66 positive-reference records predicted uncertain; 47 negative-reference records predicted resource_candidate). These are review leads, not proven errors or accuracy metrics.

The audit withholds PRE-00014 because its historical showcase note conflicts with the archived asset-pack description. It also withholds 66 Rpg2S IT last-comment-view URLs and 67 RPG Maker RU user-profile URLs because the stored metadata does not reliably identify the original content post. These audit-only overrides do not rewrite PRE decisions.

Archive descriptions are available for only 27 records, tags for 27, source_tags for 25, and stored body text for none. Missing body text must not be treated as negative evidence. See `docs/classification-benchmark-2026-12-07.md` for the complete matrix and source breakdown.

## Purpose

Use the full PRE ledger as a review corpus to improve classification without turning individual preferences or one-off circumstances into global rules. The original 106-item sample remains a historical subset, not the current corpus size.

This document records findings and policy clarifications. It does not itself change runtime classification behavior.

## Initial regression sample (historical)

- Reviewed entries: 106
- Open entries: 0
- `decision=confirmed`: 43
- `decision=not_applicable`: 62
- `decision=reviewed`: 1

These decision values are not simple include/exclude labels. `confirmed` can mean the asset type was confirmed even when the note says publication is inappropriate. Do not use the field alone as a training target; normalize purpose, inclusion, evidence, and rationale.

## Editorial goal

The eventual WordPress site is intended to be a useful RPG Maker update and discovery site, not merely a personal list of free assets. **Both free and paid resources are in scope.** Paid status is metadata, not an exclusion criterion. Include useful paid assets, plugins, and development tools so readers can discover them alongside free offerings.

Where available, retain price/free status, product or store URL, creator/publisher, engine compatibility, and whether the item is a new release or update. Inclusion is not an endorsement or ranking.

## Proposed staged decision flow

1. **Determine post purpose** from source-native category/tags, title, and available description/body:
   - distributable asset
   - reusable plugin
   - general-purpose developer tool
   - durable product/store listing
   - official/product information
   - game showcase/devlog/process video
   - question/discussion
   - temporary sale/giveaway promotion
   - duplicate/reminder
   - unavailable/deleted/unclear
2. **Determine whether there is a usable deliverable or useful product listing**: downloadable free or paid resource/plugin/tool, a durable listing for a concrete product, or a clearly useful official development update.
3. **Apply persistence and duplication checks**. A temporary promotion does not make an otherwise useful product out of scope: retain the durable product entry and treat the sale as secondary metadata when useful. Exclude sale countdowns, reminders, or giveaway-only notices that add no lasting product information. Deleted or inaccessible posts should be marked unavailable rather than misclassified as non-assets.
4. **Classify the deliverable** into the existing graphic/sound/plugin taxonomy only after the post is judged in-scope.
5. **Escalate uncertainty**: inspect body and destination page when title/source metadata is insufficient; inspect image content only when a graphic asset is a plausible candidate and an image is available. If still unclear, create a human review item.

The purpose stage and asset taxonomy should remain separate. A post can mention a plugin but still be a question, showcase, reminder, or transient promotion. Likewise, the fact that a product is paid, sold by a third-party store, or hosted on the creator's own website is not a reason to exclude it.

## Strong recurring exclusion signals

Candidates for general rules, subject to regression testing:

- Game showcases and screenshots without a reusable deliverable.
- Development-process videos, progress updates, and game-setting introductions.
- Questions, troubleshooting requests, and general discussion without a concrete resource.
- Sample images or previews without an actual downloadable resource or durable product listing.
- Duplicate reminders of previously published content.
- Deleted posts: do not infer content from title alone; mark unavailable and do not register.
- Sale countdowns, discount reminders, or giveaway-only announcements when they add no lasting product information.

## Inclusion signals

- Downloadable graphics, sprites, tilesets, character sheets, sound effects, and other reusable materials, whether free or paid.
- Reusable plugins actually released for others to use, whether free or paid.
- Durable listings for paid assets/plugins, including listings on a creator's own site or a third-party store.
- General-purpose developer tools, including save-file editors or visual plugin-authoring tools, whether free or paid.
- Official updates with ongoing relevance to RPG Maker development.

## Historical conflicts and exceptions

Older decisions differ on some paid-product announcements and temporary promotions. The clarified policy is that paid products themselves are in scope; do not exclude an item merely because it mentions a price or store. The distinction is between a durable product/resource entry and a transient promotion-only post. Keep a concrete new release or identifiable product listing. Exclude short-lived sale countdowns, sale reminders, or giveaway-only notices that add no lasting product information. If a post mixes a real product listing with a sale, retain the product entry and record the promotion only as secondary metadata when useful. Send borderline cases to review rather than using keyword-only rules.

Historical examples remain useful regression cases, but their old decision values should not be copied blindly. Examples include PRE-00025, PRE-00027, PRE-00035–00037, PRE-00044–00045, PRE-00047, PRE-00050, PRE-00060–00064, and later exclusions PRE-00071–00073, PRE-00080, PRE-00084, PRE-00094–00095, PRE-00099, and PRE-00104.

Other cases that must remain exceptions rather than broad rules:
- Personal taste: PRE-00009 and PRE-00059.
- Copyright/fan-work concerns: PRE-00018 and PRE-00102; do not generalize from title keywords alone.
- Deleted/unavailable items: PRE-00028, PRE-00057, PRE-00082, PRE-00089.
- User-confirmed title/description mismatches: PRE-00068 and PRE-00070.
- Duplicate merge: PRE-00087 should point to PRE-00093 rather than become a general plugin exclusion.

## Additional human-review findings (2026-10-28)

Nine additional RPG Maker RU cases were reviewed. They reinforce that the forum section alone is not proof of a distributable asset: a post may be a request, casual discussion, a service/bot announcement, a tool introduction, or a post whose external download is unavailable. Those cases were recorded as explicit human decisions in `data/review/review_decisions.json`.

One generalizable implementation change is limited to explicit request phrasing in the body. The classifier now recognizes clear request wording (including common Russian request phrases) even when the forum category says graphics/music. This request guard is intentionally weaker than confirmed distribution evidence: an explicit download/release link can still establish that the post provides a resource.

Generic phrases such as `resource pack`, `released`, and `free to use` are not, by themselves, treated as proof of a working download. The code no longer promotes those phrases alone to confirmed distribution evidence. Link reachability remains a separate availability check; the classifier must not infer that a link is broken from the title or category. Tool/service announcements and individual link failures remain case-specific unless more reviewed examples establish a safe general rule.

## Implementation plan

1. Normalize the full reviewed ledger into explicit purpose labels, inclusion decision, evidence availability, and rationale. Do not use the existing `decision` field as the sole target.
2. Add a deterministic page-purpose classifier using existing title/body/tags/category fields; emit purpose, confidence, evidence, and review status. Initially run in audit/shadow mode only; do not suppress report items automatically.
3. Add regression tests from the normalized review corpus, especially boundary cases and historical conflicts.
4. Compare current behavior against the human-reviewed cases. Fix only repeatable, generalizable errors.
5. Add body/link inspection as a fallback for uncertain cases. Image inspection should be an optional final step for plausible graphic assets, not a default for every post.
6. Enable automatic exclusion only for high-confidence, well-tested purposes. Keep uncertain and contradictory cases in human review.

## Non-goals

- Do not introduce a paid API or external model dependency by default.
- Do not train a machine-learning model from this weak-reference audit; first establish an independently verified test set.
- Do not turn individual taste, one-off copyright concerns, or unavailable pages into broad keyword rules.
- Do not exclude an item solely because it is paid, hosted on a creator's own website, or sold through a third-party store.
- Do not rewrite the existing detailed asset taxonomy until the purpose-stage audit shows that it is necessary.


## Findings from the first normalized-corpus audit

A row-by-row review of the 106 normalized cases found several deterministic edge cases worth fixing before any runtime integration:

- Negative wording such as “not a concrete asset distribution” must not count as positive evidence that a resource was distributed. The previous broad pattern could leave discussion-only posts in manual review instead of excluding them.
- English development-process videos need explicit signals (for example, “show my process”) so they are not mislabeled as potential assets solely because the note mentions sprites or characters.
- A post that provides raw, reusable source data should not be excluded only because the reviewer says it is “not an asset itself.” Keep this boundary case in manual review until use rights and practical reuse are clear.
- These fixes affect only the audit normalizer and its regression tests. They do not change the production collection or Slack report behavior.

## International source additions under test

Two English-language sources are being added on a separate branch:

- **RPG Maker Web — Resources blog** (https://www.rpgmakerweb.com/category/resources): official English resource-release and product-update posts.
- **Raizen's Plugins** (https://raizen884.itch.io/): creator's itch.io catalogue for RPG Maker plugins.

Both collectors establish a baseline on their first successful run, preventing the existing catalogue from flooding Slack as if it were new. Subsequent runs only emit newly discovered URLs. The sources are being tested in a pull request before merging into the daily workflow.


## Pending-release screening boundary (2026-11-13)

A post may be excluded as a future-only release notice only when the text explicitly indicates future availability (for example, "Coming Soon", "available soon", "近日公開", or "配布予定"), a recognized resource type is identifiable, and no current deliverable, reachable product listing, or usable/inconclusive delivery destination is present.

Generic development-progress wording is not equivalent to a release announcement. Phrases such as "currently in development", "still in development", "under development", "in development", "開発中", "制作中", "en desarrollo", and "в разработке" do not trigger pending-release exclusion on their own. A current Lite/free version, a reachable paid product listing, or a candidate delivery link that cannot be conclusively checked protects the item from automatic exclusion. An unavailable source body is never evidence that no deliverable exists.

The runtime audit records the pending-release signal and live product-listing signal separately. Storefront recognition is limited to reachable, item-specific paths on known product hosts; a generic storefront homepage is not sufficient. These rules affect only future auto-screen suggestions and do not retroactively change resolved PRE decisions.

## First corpus audit findings (2026-12-05)

A read-only review of the full 572-entry ledger identified several weaknesses in the audit-only review-note normalizer. The normalizer is not the production classifier, but its output is used to organize historical examples; false labels here would contaminate any later benchmark.

- The duplicate pattern matched the generic word `統合`, so PRE-00570's `統合フレームワーク` could be mislabeled as a duplicate. Duplicate detection must rely on explicit duplicate/reminder wording.
- The preview pattern matched generic `サンプル` and `素材そのものではない`. This could mislabel PRE-00004 (a real tileset collection that includes samples), PRE-00141 (a free music distribution thread with samples), and PRE-00091 (a developer tool that is not an asset but is explicitly in scope).
- The unavailable pattern matched bare `削除`, including wording such as `記録は削除せず` in PRE-00504. It also conflated inaccessible source text with deleted content.
- Access restrictions, failed page fetches, and deletion are separate states. A failed fetch or login/member gate is not proof that the content is absent; a separate public source or user confirmation may still establish the post's purpose.

The audit-only normalizer was narrowed accordingly and regression cases were added. Access-restricted or incomplete-fetch examples now remain in manual review; only explicit deletion wording is treated as unavailable. These changes do not alter runtime collection, Slack reporting, PRE decisions, or Archive data.

The full-corpus classifier audit is generated in shadow mode by `tools/audit_review_corpus_classifier.py`. It supplies only source-side fields to the current classifier, deliberately excludes human review notes and decisions from classifier input, and reports disagreements against weak reference groups. Those groups are derived from review notes and are **not a gold-standard test set**. Do not publish precision/recall figures from this audit without a separately verified, representative human-labeled sample.
