# Benchmark v2 — holdout fixes and tuning iteration 6 (2026-12-14)

## Request

Owner asked to fix the holdout expected answers for x-026 and x-044, add the SDK scale-check gap to the follow-ups, apply tuning plan 06 and run iteration 6.

## Problems and root causes

* x-026 and x-044 failed because their expectations had columns the questions don't ask for. The grader accepts extra Genie columns (25 GOOD results in iteration 5) but fails missing ones.
* x-043 failed in iteration 5 because Genie summed snapshot measures across the four valuation dates in each valuation year; `Valuation Year` had no comment.
* The SDK scale check never fires: eval result details carry no rows, so `Result.rows` is empty for every result.

## Changes

* `docs/tuning/benchmark/cross_view.yml`: x-026 and x-044 expectations and tags trimmed to the asked-for columns (holdout set changed, owner decision).
* `docs/tuning/benchmark/group_b.yml`: b-019 groups by `Business Type` (same rows; closes the coverage gap from iteration 5).
* `mv_mkgs_insurance_claim_development.yml`: `Valuation Year` comment (latest date per year for snapshot measures; per-date questions keep `Valuation Date`); `Incurred to Date` comment extended.
* Agent JSON and `.rendered/`: the three benchmark SQL strings.
* `docs/sessions/2026-12-12_build-2-reset.md`: SDK follow-ups 13 (scale check) and 14 (expectation lint).

## Evidence

* New expectations run on the warehouse and match Genie's earlier rows; coverage problems 0.
* YAML validate 0 errors; `bundle validate --strict` OK; deploy; register run 224525913368305 SUCCESS; comments live; six tags restored and verified.
* Agent JSON equals `space_to_json`; rendered equals `render_space_text`; validate 0; render check (6, []); agents deployed (version 10); live space 148 benchmarks with new SQL.
* Eval `01f1f77072381fdfa3f2a72979a6bb49` (148 unique ids, counts verified): tuning 113/116 = 97.4%, holdout 28/32 = 87.5%.

## Decisions and outcomes

* x-043 fixed; all 28 claim-development questions GOOD. Holdout a-015, x-026, x-044 now pass.
* New tuning failures a-044, b-030, x-035 are ambiguous wording, unrelated to plan 06.
* `benchmark.asymptote`: exhausted=true (6 plans), reached=false. No plan 07. The owner decides on acceptance; the assistant does not write `owner_acceptance.md`.

## Files modified

* docs/tuning/benchmark/cross_view.yml, docs/tuning/benchmark/group_b.yml, docs/tuning/benchmark_fixes.md
* ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_claim_development.yml
* ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json (and `.rendered/`)
* docs/tuning/v2/accuracy_history.json, README.md, tuning_plan_06.md, iterations/06.md (new), tuning_summary.md (new)
* docs/sessions/2026-12-12_build-2-reset.md, docs/sessions/2026-12-14_v2-tuning-iteration-06.md (new), docs/sessions/INDEX.md
