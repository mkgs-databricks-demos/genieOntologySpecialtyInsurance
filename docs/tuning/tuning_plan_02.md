# Tuning Plan 02 (from iteration 1)

**Status: applied in iteration 2** (session 13, eval run `01f1ed98470b197aa3b478cc2895f49c`, started 2026-12-01T15:02:50Z): tuning 102/127 = 80.3% (+12.6 pp), holdout 27/39 = 69.2% (+2.6 pp). See `iterations/02.md`.

Agent: `mkgs_insurance_agent` (dev space `01f1ed82fa39106e89b0b6ba3b66888c`). Iteration 1 eval run `01f1ed90cd5f1ca3bed2dde8b7db95fc`, started 2026-12-01T14:09:20Z.

| split | baseline | iteration 1 |
|---|---|---|
| tuning | 70/127 = 55.1% | 86/127 = 67.7% |
| holdout | 25/39 = 64.1% | 26/39 = 66.7% |

Holdout is read as numbers only. Only tuning-split failures are triaged; no holdout id is cited. 41 tuning failures (40 cross-view, 1 single-view: b-033).

## Root pattern

25 of 41 failures are refusals. 20 explicitly cite the space's text instruction (`ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json`, `instructions.text_instructions[0].content[0]`): "Line of business, sub line, broker, carrier and underwriting year are only available in the premium metric view; claims, exposure and renewal metrics cannot be broken down by them, and loss ratio, claim frequency and premium to sum insured rate cannot be computed because claims, exposures and renewals are not joined to policies. Say so instead of combining views." The other 5 (x-029, x-030, x-036, x-041, x-043) use the same wording. Since iteration 1, the metric view comments (A1) tell Genie how to combine views on `Policy ID`; the instruction now contradicts them and wins.

## Actions by layer (ladder order)

### Agent: remove the contradicting instruction (G1)

| # | step | change | question ids | expected effect | status | outcome |
|---|---|---|---|---|---|---|
| G1 | 9 (removal) | Delete `content[0]` above from `text_instructions[0]`; keep `content[1]` (retention basis). No new instruction or example SQL is added. Then `geniespace render --params docs/registration/resolved_target.json --check`, `bundle deploy --target dev` of `ontology-genie-agents`. | x-001, x-002, x-004, x-006, x-007, x-008, x-014, x-025, x-027, x-028, x-029, x-030, x-031, x-032, x-035, x-036, x-038, x-039, x-040, x-041, x-043, x-046, x-065, x-071, x-072 | refusals stop; Genie follows the A1 metric view comments | applied | 0 refusals remain; 14 of the 25 G1 ids now pass; the other 11 (x-002, x-004, x-031, x-032, x-036, x-039, x-040, x-041, x-043, x-046, x-072) return real SQL (see iterations/02.md value diffs). Holdout rose, so no revert |

Why an agent change is first here: it is not a new instruction. The skill forbids instructions that restate metric view metadata; this one restates the pre-tuning view headers and is now wrong. The metric view step for these failures (step 1, A1) was already applied in iteration 1 and is blocked only by this text.

Exhaustion records (the same for every G1 id):

```json
{"question_ids": ["x-001", "x-002", "x-004", "x-006", "x-007", "x-008", "x-014", "x-025", "x-027", "x-028", "x-029", "x-030", "x-031", "x-032", "x-035", "x-036", "x-038", "x-039", "x-040", "x-041", "x-043", "x-046", "x-065", "x-071", "x-072"],
 "category": "Join issue",
 "tried": [{"step": 1, "iteration": 1, "result": "still failing: refusal cites or repeats the space text instruction"},
           {"step": 2, "iteration": 1, "result": "not applicable: no wrong term; Genie names the right measures and dimensions"},
           {"step": 3, "iteration": 1, "result": "not applicable: same reason as step 2"},
           {"step": 4, "iteration": 1, "result": "not applicable: no unit problem"},
           {"step": 5, "iteration": 1, "result": "not applicable: no expression or filter is wrong"},
           {"step": 6, "iteration": 1, "result": "not applicable: measures exist; the answer combines two views"},
           {"step": 7, "iteration": 1, "result": "deferred (A2): needs an owner-agreed dedupe rule for the many_to_many policy key; re-assess after G1"},
           {"step": 8, "iteration": 1, "result": "not applicable: the glossary does not forbid combining views; the agent text does"}],
 "change": "remove one existing instruction; add nothing"}
```

### All four views (conditional)

| # | step | change | question ids | expected effect | status | outcome |
|---|---|---|---|---|---|---|
| A2 | 7 | Policy-grain dimension join (one row per `Policy ID`) on claims, exposure and renewals, as in plan 01. Apply only if refusals remain after G1 and the owner has agreed a dedupe rule; otherwise mark `not applied` with the reason. | any G1 id still refusing | single-view answers by policy attribute | not applied | condition not met: no G1 id still refuses. Still no owner dedupe rule |

### `mv_mkgs_insurance_renewals`

| # | step | change | question ids | expected effect | status | outcome |
|---|---|---|---|---|---|---|
| R3 | 1 | `comment` on `Bound Renewal Premium`: for its share of written premium, divide by `Gross Written Premium` from `mv_mkgs_insurance_premium` (CROSS JOIN of one-row CTEs); `Premium Renewal Retention Rate` is over expiring premium, not written premium. | x-010 | right denominator | applied | x-010 passes |
| R4 | 1 | `comment` on `Weighted Prior Three Year Loss Ratio`: the expiring account's historical ratio, not the book's actual loss ratio; actual loss ratio = `Incurred Loss` (claims) / `Gross Written Premium` (premium). | x-022 | actual loss ratio from claims and premium | applied | x-022 passes |
| R5 | 8 | If a glossary term for premium retention exists in `docs/semantics/`, state that the rate is a fraction shown as a percentage, and update its DRAFT UC Page. Otherwise mark `not applicable`. | b-033 | Genie stops multiplying by 100 | applied | glossary term updated, DRAFT page 2d51ae45-5072-45a4-97a9-8d2046feccbc upserted (body); b-033 passes |

b-033 exhaustion so far: step 1 (iteration 1, still failing: `MEASURE(...) * 100`), step 4 (iteration 1, `format: percentage` was already set, still failing). Steps 2, 3 do not apply (the measure is picked correctly). Step 8 is R5. Only after R5 fails may an agent step be considered.

## Failure classification (tuning split only, one category each)

| id | category | ladder step | evidence |
|---|---|---|---|
| x-001, x-002, x-004, x-006, x-007, x-008, x-014, x-025, x-027, x-028, x-029, x-030, x-031, x-032, x-035, x-036, x-038, x-039, x-040, x-041, x-043, x-046, x-065, x-071, x-072 | Join issue | G1, then 7 | refusal (no SQL or `SELECT '<message>'`) |
| x-010 | Synonym gap | 1 (R3) | used `Premium Renewal Retention Rate` (renewals only) instead of bound premium / GWP |
| x-022 | Ambiguity | 1 (R4) | "actual loss ratio" answered with `Weighted Prior Three Year Loss Ratio` |
| x-042 | Join issue | G1, then 7 | answered from renewals only; sub-class breakdown dropped |
| b-033 | Unit / format | 8 (R5) | `MEASURE(\`Premium Renewal Retention Rate\`) * 100` |
| x-047 | Benchmark defect | none | question asks only the open-claim count; expected SQL also returns `Case Reserve`. Report only |
| x-005, x-009, x-012, x-021, x-048, x-050, x-051, x-054, x-062, x-066, x-069 | Join issue (provisional) | confirm first | Genie combined views itself, but the grader marked BAD. Their SQL was only partly read in triage and the eval returns no rows, so the cause is not known yet. Iteration 2: confirm with `benchmark.run_benchmark` value diffs (with `warehouse_id`) before tuning for them. x-005, x-021, x-048 passed at baseline (regressions; may be answer variance) |

Counts: Join issue 37 (11 provisional), Synonym gap 1, Ambiguity 1, Unit / format 1, Benchmark defect 1 (total 41).

## Order for iteration 2

1. R3, R4 (YAML): validate, `bundle deploy` ontology-metric-views, `bundle run register_metric_views --target dev`.
2. R5 (glossary/Page) if applicable.
3. G1 (agent): render `--check`, `bundle deploy` ontology-genie-agents.
4. Re-evaluate once, after all three. If holdout falls while tuning rises, revert G1 first.

## Stop-rule state

`benchmark.asymptote`: not reached (1 tuning plan applied; at least 3 needed).
