# Report Simulation Results — mkgs_insurance

Session 18 (wave 14), build run `491547792738296`. Genie space `01f1ed82fa39106e89b0b6ba3b66888c` ([dev matthew_giglia] Specialty Insurance Agent). Personas: `personas.md`. Ground truth: `ground_truth/*.sql` over `hls_fde_dev.specialty_insurance` source tables, run on warehouse `a9d5661ba5d1d6b5`.

Independence: no file under `docs/tuning/` and no agent instructions were read to write the personas, questions or ground truth.

Grading: `scalar` = some result cell within 1% relative of ground truth (unit shift x100 or /100 accepted for fraction vs percent); `scalar_any` = either accepted reading; `top` = first result row carries the ground-truth label; `grouped` = every ground-truth group present with a value within 1%. A turn without a SUCCEEDED query result fails.

## Overall

| report | turns | pass | score |
|---|---|---|---|
| R1 underwriting portfolio | 8 | 8 | 100.0% |
| R2 claims review | 8 | 6 | 75.0% |
| R3 renewal pipeline | 8 | 8 | 100.0% |
| R4 exposure accumulation | 8 | 8 | 100.0% |
| **overall** | **32** | **30** | **93.75%** |

Target 80%: met.

## ground_truth

| file | written (UTC) | statements | state | report run started (UTC) | written before run |
|---|---|---|---|---|---|
| `ground_truth/r1_underwriting_portfolio.sql` | 2026-12-01T17:56:10.687Z | 8 | 8/8 SUCCEEDED | 2026-12-01T17:57:16.798Z | yes |
| `ground_truth/r2_claims_review.sql` | 2026-12-01T17:56:10.731Z | 8 | 8/8 SUCCEEDED | 2026-12-01T17:59:53.501Z | yes |
| `ground_truth/r3_renewal_pipeline.sql` | 2026-12-01T17:56:10.835Z | 8 | 8/8 SUCCEEDED | 2026-12-01T18:01:47.140Z | yes |
| `ground_truth/r4_exposure_accumulation.sql` | 2026-12-01T17:56:10.613Z | 8 | 8/8 SUCCEEDED | 2026-12-01T18:04:01.896Z | yes |

Write time = workspace `modified_at`. Statements were read back from the files on disk and run with the Statement Execution API.

## Conversations

| report | conversation id | started (UTC) | ended (UTC) |
|---|---|---|---|
| R1 | `01f1edb0a5561f2c9825953e517a5115` | 17:57:16 | 17:59:41 |
| R2 | `01f1edb102b516868067f39b3219815b` | 17:59:53 | 18:01:47 |
| R3 | `01f1edb1466f1a34aae7e3ac72b8ebfe` | 18:01:47 | 18:04:01 |
| R4 | `01f1edb196c11bbebb77899f1af03b5b` | 18:04:01 | 18:06:09 |

One conversation per report: turn 1 via `start_conversation_and_wait`, turns 2-8 via `create_message_and_wait` in the same conversation.

## R1 — Underwriting portfolio review (8/8)

| turn | question | ground truth | Genie result | grade |
|---|---|---|---|---|
| 1 | Total GWP | 6,178,068,865.97 | 6,178,068,865.97 | pass |
| 2 | GWP by line of business | Aviation 2,084,520,907.85; Construction 2,066,050,503.45; Marine 2,027,497,454.67 | same | pass |
| 3 | Line with highest NWP | Aviation (1,509,429,865.03) | Aviation (1,509,429,865.03) | pass |
| 4 | Ceded premium ratio by line | Aviation 0.2759; Construction 0.2782; Marine 0.2775 | same | pass |
| 5 | Active policies | 1,728 rows or 126 distinct policy ids | 126 | pass (scalar_any) |
| 6 | Top 3 brokers by GWP | Gallagher Re, Marsh McLennan, Howden Group | same, same values | pass |
| 7 | GWP by underwriting year | 2022-2025 (4 years) | same | pass |
| 8 | Carrier with most GWP | Beazley Group (601,950,035.18) | Beazley Group (601,950,035.18) | pass |

## R2 — Monthly claims review (6/8)

| turn | question | ground truth | Genie result | grade |
|---|---|---|---|---|
| 1 | Total incurred | 3,653,830,247.22 | 3,653,830,247.22 | pass |
| 2 | Open claims | 1,280 (`claim_status = 'Open'`) | 1,892 (`MEASURE(Open Claim Count)`) | **fail** |
| 3 | Loss type with highest severity | Delay (1,279,673.27) | Delay (1,279,673.27) | pass |
| 4 | Paid to incurred ratio | 0.6471 | 0.6471 | pass |
| 5 | IBNR to case reserve ratio | 0.5349 | 0.5349 | pass |
| 6 | Average reporting lag (days) | 14.49 | 14.49 | pass |
| 7 | Claims by severity | Low 1,577; Medium 1,326; High 285; Catastrophic 13 | same | pass |
| 8 | Adjuster with most claims | McLarens (656) | no query; "no adjuster field in the available tables" | **fail** |

## R3 — Renewal pipeline review (8/8)

| turn | question | ground truth | Genie result | grade |
|---|---|---|---|---|
| 1 | Renewal retention rate | 0.4622 | 0.4622 (plus extra columns) | pass |
| 2 | Lost to competitor | 243 | 243 | pass |
| 3 | Top competing carrier | Munich Re Specialty (84) | Munich Re Specialty (84) | pass |
| 4 | Premium-weighted rate change | 2.7322 (percent units) | 0.027322 (fraction, shown as 2.73%) | pass (unit shift) |
| 5 | Bound quoted GWP | 2,032,032,052.85 | 2,032,032,052.85 | pass |
| 6 | Renewals by broker recommendation | Renew 862; Shop 664; Restructure 168 | same | pass |
| 7 | Premium renewal retention rate | 0.4851 | 0.4851 | pass |
| 8 | Renewals by status | Bound 783; Quoted 628; Lost to Competitor 243; Declined 40 | same | pass |

## R4 — Exposure accumulation review (8/8)

| turn | question | ground truth | Genie result | grade |
|---|---|---|---|---|
| 1 | Total sum insured | 104,119,047,398.95 | 104,119,047,398.95 | pass |
| 2 | Territory with largest sum insured | North America (11,488,324,136.92) | North America (11,488,324,136.92) | pass |
| 3 | Average risk score by classification | ABS 5.466; Bureau Veritas 5.551; ClassNK 5.810; DNV 5.341; Lloyds Register 5.562 | same | pass |
| 4 | Exposures with risk score >= 7 | 1,096 | 1,096 | pass (text answer says "average risk score") |
| 5 | Asset type with highest deductible | Tunnel (17,523,867.98) | Tunnel (17,523,867.98) | pass |
| 6 | Exposure record count | 3,285 | 3,285 | pass |
| 7 | Deductible / sum insured | 0.002711 | 0.002711 | pass |
| 8 | Average sum insured | 31,695,296.01 | 31,695,296.01 | pass |

## Findings and backlog

1. **Open Claim Count semantics (R2 t2).** The metric view measure counts every non-Closed claim (Open 1,280 + Reserved 502 + Reopened 110 = 1,892). A claims manager asking for "open" claims means the `Open` status. Backlog: rename the measure (e.g. `Outstanding Claim Count`) or add a status-specific measure, and say in its comment which statuses it covers.
2. **Adjuster not exposed (R2 t8).** `claims.adjuster_name` exists in the source, but Genie reports no adjuster field, so the claims metric view does not expose it as a dimension. Backlog: add `Adjuster` as a dimension of `mv_mkgs_insurance_claims`.
3. **Rate change units (R3 t4).** Source `rate_change_pct` is in percent units (2.73), and the measure returns a fraction (0.0273). The answer is correct, but a downstream user reading the raw value may misread it.
4. **Active policy count (R1 t5).** Genie counted distinct policy ids (126), not rows (1,728). Both are accepted because `policies.policy_id` repeats in the source data (a known generator defect).
5. Overall score 93.75% is above the 80% target; nothing is gated.
