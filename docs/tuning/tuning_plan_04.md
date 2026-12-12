# Tuning Plan 04 — mkgs_insurance_agent

Written by: iteration 3 (2026-12-12), from the tuning-split failures of eval run `01f1f650af4211168343886cae4fe9ae`.
Applied by: iteration 4 (conditional: run `benchmark.asymptote` first; apply only if it returns `reached=false`).

**APPLIED 2026-12-12 by session 15 (run 1030846869071299).** `asymptote` before applying: reached=false (last deltas 0.0 / 3.48 pp, holdout gap 3.125 pp). Agents redeployed (dev, deployment version 4); eval run `01f1f65696d01b418aa735cb6d10fffe`: tuning 100/115 = 87.0% (-0.9 pp), holdout 25/32 = 78.1% (-3.1 pp).
Rule: MV-first (ladder steps 1-8 before 9-10). Holdout: numbers only.

Iteration 3: tuning 101/115 = 87.8% (+3.5 pp), holdout 27/32 = 84.4%. 14 tuning failures: Unit / format 1, Benchmark defect 13.

## Actions by metric view

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| — | — | — | — | none: the only non-defect failure (x-043) has every applicable step 1-8 tried | — | — | — |

### Glossary / UC Pages

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| — | — | — | — | none (step 8 tried for x-043 in iteration 3) | — | — | — |

### Agent (steps 9-10, exhaustion record required)

| # | Question ids | Category | Ladder step | Change | Exhaustion record | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 1 | x-043 | Unit / format | 9 instruction | One text instruction in `ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json`: "When you divide one amount by another across metric views (for example incurred to date as a percentage of earned premium), return the ratio as a 0-1 fraction (0.55 = 55%); do not multiply by 100." Render with `geniespace render --params docs/registration/resolved_target.json --check`, then `bundle deploy` ontology-genie-agents (dev). It must not restate a single measure's metadata; it covers only the computed cross-view ratio, which no metric view carries | complete, below | applied | x-043 FIXED (Genie now returns `try_divide(incurred_to_date, earned_premium)`, no x100). No cross-view ratio question regressed: of 14 tuning cross-view questions that divide, only x-029 and x-047 fail, both carried benchmark defects. Added as a second line of the single `text_instructions` entry (the SDK keeps one entry); the line starts with a newline because the Genie API concatenates lines. Kept |

Risk: build 1 showed that an agent instruction can contradict metric view text and regress cross-view questions. If iteration 4 shows any regression in a cross_view question that computes a ratio, revert action 1 in plan 05.

## Exhaustion records

```json
[
  {"question_id": "x-043", "category": "Unit / format",
   "tried": [{"step": 1, "iteration": 2, "result": "still failing: claim_development view comment says 'as a percentage of' amounts are 0-1"},
             {"step": 2, "iteration": 2, "result": "not applicable: cross-view ratio, no single measure to add synonyms to"},
             {"step": 3, "iteration": 3, "result": "not applicable: no single measure or dimension to rename"},
             {"step": 4, "iteration": 2, "result": "not applicable: format applies to a measure; the ratio is computed across views"},
             {"step": 5, "iteration": 3, "result": "not applicable: Genie uses the right measures (Incurred to Date, Earned Premium) unchanged; the x100 is in its own division"},
             {"step": 6, "iteration": 2, "result": "not applicable: needs premium at policy grain joined to claim valuations by valuation year"},
             {"step": 7, "iteration": 3, "result": "not applicable: Genie already combines the two views correctly on Underwriting Year; only the unit is wrong"},
             {"step": 8, "iteration": 3, "result": "still failing: gross/net loss ratio glossary unit notes + DRAFT pages updated"}]}
]
```

## Reverts carried from the previous iteration

| Action | Why reverted | Questions it regressed |
|---|---|---|
| — | none: plan 03 fixed 3 questions (a-006, a-008, b-017) and regressed none | — |

## Benchmark defects (for the owner, not tuned)

| Question id | Problem with the expectation |
|---|---|
| a-049, b-034, b-036, b-045, b-046, x-035, x-041, x-047 | carried from tuning_plan_01.md (x-035 passed in iteration 3) |
| b-019, b-028, b-048, x-029, x-031 | carried from tuning_plan_02.md |
| x-014 | new in iteration 3 (plan 03 watch item, failed twice): plural "which lines show the largest" question, but the expectation lists every line with no ranking |

## Carried notes

* The `mv_mkgs_insurance_claim_development` window-measure / joined-dimension defect (`SCALAR_SUBQUERY_TOO_MANY_ROWS`, sessions 10a, 10c) is still not behind any tuning failure.
* SDK gap: `benchmark.run_eval(..., questions=qs)` still returns `Result.split = None`; write the iteration failure table by hand until fixed.
* Asymptote after iteration 3: not reached (last deltas 0.0 / 3.48 pp). If iteration 4 gains less than 1.0 pp it is reached.
