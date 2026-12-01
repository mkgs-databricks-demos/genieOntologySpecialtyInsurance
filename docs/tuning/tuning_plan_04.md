# Tuning Plan 04 (from iteration 3)

**Status: applied in iteration 4** (session 15, build run `491547792738296`). YAML validated (4 files, 0 errors), `ontology-metric-views` deployed to dev, `register_metric_views` run `83437142721968` SUCCESS (16:46:08Z-16:48:34Z), comments verified on the registered views. Outcomes below are from eval run `01f1eda7328b18a69a4e4a26e1f11d9e` (started 16:49:38Z): tuning 99/127 = 78.0% (-3.1 pp), holdout 28/39 = 71.8%. `benchmark.asymptote` reached; details in `iterations/04.md`.

Agent: `mkgs_insurance_agent` (dev space `01f1ed82fa39106e89b0b6ba3b66888c`). Iteration 3 eval run `01f1ed9fd2c71d618a5ce4ac563d40da`, started 2026-12-01T15:56:51Z.

| split | baseline | iteration 1 | iteration 2 | iteration 3 |
|---|---|---|---|---|
| tuning | 70/127 = 55.1% | 86/127 = 67.7% | 102/127 = 80.3% | 103/127 = 81.1% |
| holdout | 25/39 = 64.1% | 26/39 = 66.7% | 27/39 = 69.2% | 28/39 = 71.8% |

Holdout is read as numbers only. Only tuning-split failures are triaged; no holdout id is cited. 24 tuning failures, 0 refusals, triaged by value diff (method in `iterations/02.md`, results in `iterations/03.md`).

## Root pattern

18 of 24 failures are `benchmark_defect` (expected SQL adds supporting columns or uses other labels; every Genie value matches). Nothing is tuned for them. 6 have a real cause: x100 on ratios (b-033, x-010), loss-ratio denominator limited to policies with claims (x-028, x-062), an unweighted average of a premium-weighted rate (x-042), and a year set (x-021, P3 was the wrong direction).

## Actions by layer (ladder order)

### `mv_mkgs_insurance_premium`

| # | step | change | question ids | expected effect | status | outcome |
|---|---|---|---|---|---|---|
| P4 | 1 | Replace the P3 text in the `Underwriting Year` comment: in year-aligned comparisons with another view, aggregate each view by its year in its own CTE and FULL OUTER JOIN them on the year value, returning COALESCE of the two years as the year, so a year present in either view is kept (its other-view measures are NULL). Do not use INNER or LEFT JOIN for year alignment. | x-021 | 5 rows (2022-2026) | applied | Net negative: x-021 fixed, but 8 claims-vs-premium year questions (x-013, x-014, x-015, x-016, x-018, x-019, x-020, x-022) regressed, with an added 2026 row. Should be scoped to premium vs renewals; not applied because the asymptote was reached |
| P5 | 1 | `comment` on `Gross Written Premium` (append): for a loss ratio or premium by a policy attribute (Carrier Name, Cedant Name, Broker Name, Line of Business, ...), take the denominator from this view grouped by that attribute over all policies, in its own CTE; aggregate the claims measure per Policy ID, map Policy ID to the attribute, sum by attribute, and join the two per-attribute CTEs on the attribute. Never compute the premium only over policies that also have claims (no INNER JOIN of premium per Policy ID to claims per Policy ID). | x-028, x-062 | carrier / cedant GWP equals the premium view total | applied | Partly worked: x-028 fixed; x-062 still failing (not re-triaged) |

### `mv_mkgs_insurance_renewals`

| # | step | change | question ids | expected effect | status | outcome |
|---|---|---|---|---|---|---|
| R7 | 1 | `comment` on `Bound Renewal Premium` (append): its share of written premium is returned as a fraction (0.33 = 33%); do not multiply by 100, even when the user asks for a percentage or a share. | x-010 | no `100 *` | applied | Worked: x-010 fixed |
| R8 | 1 | `comment` on `Risk Adjusted Rate Change` (append): when re-aggregating it after a per-Policy ID join to another view (for example by Sub Line), weight by Expiring Premium: return Expiring Premium per Policy ID too and compute SUM(rate * expiring premium) / SUM(expiring premium); never AVG the per-policy rates. Same rule for Exposure Change. | x-042 | Hull 0.0397 | applied | Did not work: x-042 still failing (not re-triaged) |
| P4r | 1 | `Renewal Year` comment: same FULL OUTER JOIN wording as P4 (remove "Underwriting Year as the driving (left) side"). | x-021 | consistent with P4 | applied | Applied with P4; same outcome as P4 |

### Agent (conditional, step 9)

| # | step | change | question ids | condition | status | outcome |
|---|---|---|---|---|---|---|
| G2 | 9 | One text instruction: "Ratio and rate measures are fractions (0.47 = 47%) and are displayed as percentages by their format; return them as is and never multiply a ratio by 100, including ratios you compute across views." | b-033 | apply only if b-033 was not fixed by R7 in a mid-iteration probe, or apply together with R7 and record it; must not restate a single measure comment | not applied | Condition not met: a mid-iteration probe of b-033 after registration (16:49Z) returned `MEASURE(`Premium Renewal Retention Rate`)` as is, no x100, so no agent change and no agents redeploy. b-033 still fails in the eval run, so the answer varies between runs |

b-033 exhaustion record (written before any agent change):

```json
{"question_id": "b-033", "category": "Unit / format",
 "tried": [{"step": 1, "iteration": 1, "result": "R2 fraction comment on Premium Renewal Retention Rate; passed in it. 2, failing again in it. 3 (100 * MEASURE)"},
           {"step": 2, "iteration": 4, "result": "not applicable: Genie picks the right measure"},
           {"step": 3, "iteration": 4, "result": "not applicable: name is right"},
           {"step": 4, "iteration": 1, "result": "format is already percentage"},
           {"step": 5, "iteration": 4, "result": "not applicable: expression is right"},
           {"step": 6, "iteration": 4, "result": "not applicable: measure exists"},
           {"step": 7, "iteration": 4, "result": "not applicable: single view"},
           {"step": 8, "iteration": 2, "result": "R5 glossary + DRAFT UC Page (fraction, do not x100); passed in it. 2, failing again in it. 3"}]}
```

The same x100 pattern appeared across views in iterations 2 and 3 (x-002, x-004, x-010, b-033), so one general instruction is less specific to a question than another comment. G2 is still the last resort: the session decides after R7 and records the decision.

x-021 exhaustion record: step 1 (iteration 1 A3; iteration 3 P3, wrong direction), steps 2-6 not applicable, step 7 not applicable (year alignment between aggregated CTEs), step 8 no glossary term. P4/P4r are a third, corrected step-1 attempt. If they fail, step 10 (one example SQL for the year-aligned multi-view question) may be considered in plan 05 with this record.

## Failure classification (tuning split only, one category each)

| id | category | ladder step | evidence |
|---|---|---|---|
| b-033, x-010 | Unit / format | 1 (R7), 9 (G2) | `100 * ...` on a fraction |
| x-028, x-062 | Join issue | 1 (P5) | premium per Policy ID INNER JOIN claims per Policy ID; GWP covers only policies with claims |
| x-042 | Join issue | 1 (R8) | AVG of per-policy rates; expected is premium-weighted |
| x-021 | Join issue | 1 (P4, P4r), then 10 | 4 rows vs 5; 2026 (renewals only) dropped |
| x-009, x-012, x-031, x-032, x-036, x-039, x-040, x-046, x-047, x-050, x-054, x-057, x-066 | Benchmark defect | none | every Genie column matches an expected column; expected adds supporting columns |
| b-008, x-051, x-067, x-069 | Benchmark defect | none | same numbers; label or derived columns differ |
| x-048 | Benchmark defect | none | status counts match; expected adds `expiring_premium` the question does not ask for |

Counts: Unit / format 2, Join issue 4, Benchmark defect 18 (total 24).

## Order for iteration 4

1. P4, P4r, P5, R7, R8 (YAML comments): validate, `bundle deploy` ontology-metric-views, `bundle run register_metric_views --target dev`.
2. G2 only per its condition; if applied: `geniespace render --check`, `bundle deploy` ontology-genie-agents.
3. Re-evaluate once with `benchmark.run_eval(space_id, ws, questions=qs)` so results carry benchmark ids and splits.
4. Owner: decide on re-baselining the 18 benchmark_defect questions (tuning cannot change them).

## Stop-rule state

`benchmark.asymptote`: not reached (3 plans applied; last deltas +12.6 pp, +0.8 pp; each of the last 2 must be < 1.0). If iteration 4 gains < 1.0 pp, the rule is met.
