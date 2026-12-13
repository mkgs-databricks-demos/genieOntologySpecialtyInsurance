# Tuning Plan 03 (round 2) — mkgs_insurance_agent

Written 2026-12-13 from iteration-2 tuning results, eval `01f1f70be3d51d578e8b5dacd31530ea`. NOT APPLIED.

Tuning 112/116 (96.6%); holdout 25/32 (78.1%). Two fix iterations completed; minimum three. Holdout numbers only: no holdout-targeted changes. Benchmark remains frozen.

## Actions (MV-first, step 1)

### 1. Scope renewal-flag labels — x-030

File: `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_premium.yml`, dimension `Is Renewal Policy`.

Replace the plan-02 sentence `Group by this flag as it is (true = renewal business, false = new business); do not relabel it with CASE` with:

> For a breakdown from this view alone, group by this flag as it is (true = renewal business, false = new business). For a comparison with submissions by new versus renewal business, map false to 'New' and true to 'Renewal' to align with Submission Type. Aggregate each view by its own business classification before combining; do not derive Submission Type from the policy flag.

Reason: iteration 2 returned matching numeric premium totals but boolean labels, while x-030 expects the common New/Renewal classifications. The generated policy-ID join is also semantically unnecessary and could hide classification differences. Keep the two synonyms. Check actual Submission Type values before applying this wording.

Expected: x-030 GOOD; b-019 and b-017 stay GOOD. If b-019 regresses solely on equivalent readable labels, record the representation conflict rather than imposing another universal label rule.

### 2. Scalar empty exposure total — a-049

File: `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_exposure.yml`, measure `Total Sum Insured`.

Append to existing comment:

> When asked for a single total for one filtered policy, return one scalar total without grouping by Policy ID. If no exposure rows match, return COALESCE(MEASURE(`Total Sum Insured`), 0). Do not apply this rule to a request for a list or breakdown of policies.

Reason: generated GROUP BY returned no rows for POL-000006; expected ungrouped COALESCE returned 0. No measure expression change. Check other tuning questions using this measure for regressions.

## Deployment and checks

1. Validate all six YAMLs, rebuild/verify manifest, validate dev bundle, deploy and run register_metric_views. Require SUCCESS and smoke/cardinality checks.
2. Read back changed comments. Restore existing six mkgs_insurance domain tags if registration removes them; verify exact assignments.
3. Evaluate all 148 questions with unchanged splits; independently check IDs and GOOD/BAD counts. Append v2 history and write iterations/03.md.
4. Apply SDK asymptote to v2 history; do not use old-benchmark history. Write next plan if not converged.

## Unchanged / deferred

* Keep plan-02 age-to-age and Renewal ID comments: all their targeted questions pass.
* No agent additions, glossary edits or benchmark changes. Ratio instruction remains; plan-02 ratio-scale revert condition was not established.
* x-035 and x-039 remain tuning benchmark-defect candidates for owner decision. Holdout defect candidates remain untouched; no holdout contents used to select actions.

## Action tracking

| Action | Status | Outcome |
| --- | --- | --- |
| 1 | pending | |
| 2 | pending | |
