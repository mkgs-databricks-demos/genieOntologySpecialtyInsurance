# Benchmark Group A: Authoring Notes (session 10a)

* Run: 1030846869071299, wave 6, 2026-12-12. Data as_of 2026-12-10.
* View group A = first half of `ontology-metric-views/metric_views/manifest.json` by name: `mv_mkgs_insurance_claim_development`, `mv_mkgs_insurance_claims`, `mv_mkgs_insurance_exposure`.
* File: `docs/tuning/benchmark/group_a.yml`, 51 questions, ids `a-001` .. `a-051` (prefix `a-`, unique across the set).
* Expected SQL: tokenized `${target_catalog}.${target_schema}`, rendered to the dev target (`docs/registration/resolved_target.json`) and run read-only on the project warehouse through the Statement Execution API. Every statement was run twice (stability check); both rounds SUCCEEDED for all 51. Statement ids below are from the second round.

## Statement results

| Id | View | Type | State | Rows | Statement id |
|---|---|---|---|---|---|
| a-001 | claim_development | breakdown | SUCCEEDED | 56 | `01f1f63a-45f4-182a-95fc-68ed316165d4` |
| a-002 | claim_development | time | SUCCEEDED | 12 | `01f1f63a-463d-1856-9139-00897ff994dc` |
| a-003 | claim_development | simple | SUCCEEDED | 1 | `01f1f63a-468c-125e-908d-dfed58db7921` |
| a-004 | claim_development | synonym | SUCCEEDED | 3 | `01f1f63a-46cc-1397-a822-d40d255c6666` |
| a-005 | claim_development | breakdown | SUCCEEDED | 5 | `01f1f63a-4711-17b1-89c1-3890b557d00f` |
| a-006 | claim_development | filter | SUCCEEDED | 4 | `01f1f63a-4752-134c-9c0b-93a769a64c74` |
| a-007 | claim_development | ratio | SUCCEEDED | 16 | `01f1f63a-4794-1d16-aef8-1316169f6a4f` |
| a-008 | claim_development | edge | SUCCEEDED | 1 | `01f1f63a-47da-1179-ae34-b6c9745510df` |
| a-009 | claim_development | breakdown | SUCCEEDED | 3 | `01f1f63a-4820-1036-b6ee-6f5d4c7d8f14` |
| a-010 | claim_development | filter | SUCCEEDED | 4 | `01f1f63a-486e-170c-975f-d146126cff97` |
| a-011 | claim_development | simple | SUCCEEDED | 1 | `01f1f63a-48b3-18bc-9f1e-c3776dc8dd47` |
| a-012 | claim_development | edge | SUCCEEDED | 1 | `01f1f63a-48f3-11f8-b4f6-ea24262faa38` |
| a-013 | claim_development | filter | SUCCEEDED | 8 | `01f1f63a-4938-18dc-8da7-4408e578c132` |
| a-014 | claim_development | filter | SUCCEEDED | 15 | `01f1f63a-4977-1816-8fa6-bd6f077a96a0` |
| a-015 | claim_development | time | SUCCEEDED | 4 | `01f1f63a-49bc-16bc-a4c8-9faf35894d78` |
| a-016 | claim_development | synonym | SUCCEEDED | 1 | `01f1f63a-49fe-15e0-8f76-dfe1fdd40be9` |
| a-051 | claim_development | filter | SUCCEEDED | 1 | `01f1f63a-4a42-1c9c-aa6f-26b844957e86` |
| a-017 | claims | simple | SUCCEEDED | 1 | `01f1f63a-4a87-15a5-90b5-c095a53627e5` |
| a-018 | claims | breakdown | SUCCEEDED | 3 | `01f1f63a-4afa-12d5-9b44-1cb6184f5054` |
| a-019 | claims | synonym | SUCCEEDED | 5 | `01f1f63a-4b6b-1ab6-a133-11f620211cc1` |
| a-020 | claims | breakdown | SUCCEEDED | 5 | `01f1f63a-4bad-11c9-9edb-cdcfc5ac740b` |
| a-021 | claims | filter | SUCCEEDED | 5 | `01f1f63a-4c16-19c4-93b3-6daf45917093` |
| a-022 | claims | ratio | SUCCEEDED | 4 | `01f1f63a-4c59-129c-a489-59660fd9b956` |
| a-023 | claims | ratio | SUCCEEDED | 5 | `01f1f63a-4c9d-1625-92a6-32879546f056` |
| a-024 | claims | breakdown | SUCCEEDED | 4 | `01f1f63a-4cdd-1447-9584-2f54b6fed3fd` |
| a-025 | claims | time | SUCCEEDED | 12 | `01f1f63a-4d1a-183a-b8e4-bfdac18efafe` |
| a-026 | claims | time | SUCCEEDED | 12 | `01f1f63a-4d5d-1ac0-885b-c2fc47db31f8` |
| a-027 | claims | synonym | SUCCEEDED | 3 | `01f1f63a-4da2-102a-aad8-dc4e6dee4a41` |
| a-028 | claims | filter | SUCCEEDED | 8 | `01f1f63a-4de5-1d78-8205-66ed42674b0b` |
| a-029 | claims | breakdown | SUCCEEDED | 6 | `01f1f63a-4e28-15ff-844e-2d96b13b50f5` |
| a-030 | claims | filter | SUCCEEDED | 5 | `01f1f63a-4e6a-11bb-b2d9-c52e49733143` |
| a-031 | claims | simple | SUCCEEDED | 1 | `01f1f63a-4ead-1a6f-a9a2-cd83213259b5` |
| a-032 | claims | filter | SUCCEEDED | 1 | `01f1f63a-4eee-180b-892b-002f7fc5d43b` |
| a-033 | claims | edge | SUCCEEDED | 1 | `01f1f63a-4f30-1be2-9d47-82d080df2044` |
| a-034 | claims | filter | SUCCEEDED | 1 | `01f1f63a-4f9d-13e5-83fb-e9d73614ec3b` |
| a-035 | exposure | synonym | SUCCEEDED | 1 | `01f1f63a-5005-145a-b380-1e848a4a82a4` |
| a-036 | exposure | breakdown | SUCCEEDED | 20 | `01f1f63a-5040-1508-93c5-7542d26e6697` |
| a-037 | exposure | breakdown | SUCCEEDED | 3 | `01f1f63a-507d-1642-97cb-364edf0444b3` |
| a-038 | exposure | breakdown | SUCCEEDED | 17 | `01f1f63a-50b9-1ab1-9253-f64c3cd48634` |
| a-039 | exposure | filter | SUCCEEDED | 15 | `01f1f63a-50f6-1b08-af3a-b51d9c532ed8` |
| a-040 | exposure | breakdown | SUCCEEDED | 5 | `01f1f63a-5134-11f7-a02d-75080faae7a1` |
| a-041 | exposure | ratio | SUCCEEDED | 4 | `01f1f63a-5171-118b-af43-384db62c44c6` |
| a-042 | exposure | filter | SUCCEEDED | 6 | `01f1f63a-51ab-1a02-8c02-2118f346cbcd` |
| a-043 | exposure | time | SUCCEEDED | 5 | `01f1f63a-51e4-18d2-ab25-b59a91665f12` |
| a-044 | exposure | filter | SUCCEEDED | 8 | `01f1f63a-5224-1204-9746-1c8ed51aeca7` |
| a-045 | exposure | simple | SUCCEEDED | 1 | `01f1f63a-5264-1088-900c-1c75fd1c9956` |
| a-046 | exposure | synonym | SUCCEEDED | 6 | `01f1f63a-52a1-1fd8-8e43-fd2fa552d807` |
| a-047 | exposure | filter | SUCCEEDED | 3 | `01f1f63a-52db-1def-8fd8-ed6dba8b3b05` |
| a-048 | exposure | filter | SUCCEEDED | 1 | `01f1f63a-531a-175b-9583-dc46add529be` |
| a-049 | exposure | edge | SUCCEEDED | 1 | `01f1f63a-535d-1f75-a797-75cccb18bba6` |
| a-050 | exposure | synonym | SUCCEEDED | 1 | `01f1f63a-539a-1db7-a79b-4439fe42ffbe` |

## Coverage (benchmark.coverage on group_a.yml + the 3 group A view YAMLs, SDK 0.1.2)

* Total 51. Per view: claim_development 17, claims 18, exposure 16 (each >= MIN_PER_VIEW 12).
* Every measure and every dimension of the three views is tagged at least once (no "never asked about" problems).
* Type mix: breakdown 11, filter 15, synonym 7, simple 5, time 5, edge 4, ratio 4.
* Remaining problems are set-level only and are expected for a single group file: total 51 < 100, cross-view share 0% and type `cross_view` unused. The wave gate checks the combined set (group_a + group_b + cross_view).

## Findings

### Metric view defect: window-derived measures fail when grouped by a joined dimension (`mv_mkgs_insurance_claim_development`)

Measures built on the source query's window columns (`is_latest_valuation`, `prior_incurred_to_date`, `prior_paid_to_date`) fail with `[SCALAR_SUBQUERY_TOO_MANY_ROWS] More than one row returned by a subquery used as an expression` when the query groups by a dimension that comes from the `claim` or `policy` join. Tested on the warehouse, grouping with no filter:

| Measure | Writing Entity | Line of Business | Loss Type | Accident Year (source column) |
|---|---|---|---|---|
| Claim Count, Paid to Date, Paid to Incurred Ratio | SUCCEEDED | SUCCEEDED | SUCCEEDED | SUCCEEDED |
| Incurred (Latest Valuation), Paid (Latest Valuation) | FAILED | FAILED | FAILED | SUCCEEDED |
| Incurred Development, Incurred Age-to-Age Factor | FAILED | FAILED | FAILED | SUCCEEDED |

Some filtered variants succeed (a-004: Incurred Development by Line of Business with `Valuation Year = 2026`; a-013 / a-015: filters on Line of Business with a source-column grouping), so the failure depends on the plan, not only on the columns. The original a-010 ("paid to date on catastrophic weather damage claims, by writing entity" with `Paid (Latest Valuation)`) failed and was rewritten to `Claim Count`; `Paid (Latest Valuation)` coverage moved to the new a-051 (source-column filter).

Impact: natural questions such as "incurred development by line", "link ratios by writing entity" or "latest incurred by loss type" cannot be answered from this view today, and the benchmark cannot hold them until the view is fixed. Likely fix (session 05 owns the YAML; for the owner / tuning): bring the claim and policy attributes into the source query (join inside the `source:` SELECT) instead of `joins:`, or compute the window columns in a staging view, then re-register. After the fix, the owner may want benchmark questions for these breakdowns; the benchmark is frozen after the baseline, so add them before wave 7.

### Other notes

* a-008 (incurred factor into the 3-month age) and a-049 (sum insured on POL-000006, a policy with no exposure rows) are edge questions whose correct answer is null / 0; both have `expected_answer` text.
* a-034 (reopened claims, accident year 2026) correctly returns 0.
* Agent sample questions were not read (the plan says never read agent instructions). The only known sample question, from the session 09 probe ("incurred age-to-age factor by accident year and development months"), is not reused; a-001 asks for the paid factor and a-016 for one cell.
