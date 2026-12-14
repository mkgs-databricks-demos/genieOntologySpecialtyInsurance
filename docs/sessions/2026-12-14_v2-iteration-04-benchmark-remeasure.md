# Benchmark v2 — iteration 4: Option A re-measure and plan 05 (2026-12-14)

## Request

Owner chose plan 04 Option A: fix the b-019 and x-039 expectations, re-measure, and write the next tuning plan.

## Changes

* `docs/tuning/benchmark/group_b.yml` b-019: expected SQL labels the renewal flag 'New'/'Renewal'.
* `docs/tuning/benchmark/cross_view.yml` x-039: expected SELECT drops `uw_year`.
* `ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json` and `.rendered/`: the same two SQL lines (regenerated with `to_space_benchmarks`; source equals `space_to_json`, rendered equals `render_space_text`, validate 0 errors, render check (6, [])).
* Agents bundle deployed (deployment version 8). Live space: 148 benchmarks, both new SQL texts, ratio line present. No metric view or registration changes, so the domain tags were untouched.

## Results

Eval `01f1f755a5db1e0b8871fad6536789af` (148 unique ids, counts verified): tuning 113/116 = 97.4% (-0.86 pp), holdout 26/32 = 81.3%. x-039 and holdout x-026 pass; b-019 still fails ('Renewal Business'/'New Business' labels); a-044 (top 1 vs ranking) and x-043 regressed; holdout b-031 fails again.

## Root causes and decisions

* b-019: any free-text label is a coin flip. Plan 05 adds a `Business Type` dimension ('New'/'Renewal') to the premium view so the label comes from the view (ladder step 3). Pre-check: `renewal_flag` has 0 NULLs.
* x-043: benchmark defect found. The expectation sums `Incurred to Date` over four valuation dates per year (2.57 of earned premium); the measure is a snapshot ("never sum across valuation dates"). Genie used the latest valuation date per year (0.64). Owner fix proposed in plan 05; not tuned toward.
* a-044: variance (passed in iterations 1-3); optional reword.
* Stop rule: not reached (last deltas 1.72, -0.86). Checked scenarios: iteration 5 converges at 114/116 or 116/116 with holdout at least 26/32; 115/116 or holdout 25/32 does not.

## Files modified

* docs/tuning/benchmark/group_b.yml, docs/tuning/benchmark/cross_view.yml
* ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json, ontology-genie-agents/.rendered/mkgs_insurance_agent.geniespace.json
* docs/tuning/benchmark_fixes.md
* docs/tuning/v2/accuracy_history.json, README.md, tuning_plan_04.md
* docs/tuning/v2/iterations/04.md (new), docs/tuning/v2/tuning_plan_05.md (new)
* docs/sessions/2026-12-14_v2-iteration-04-benchmark-remeasure.md (new), docs/sessions/INDEX.md
