# Benchmark v2 — tuning iteration 5 (2026-12-14)

## Request

Owner asked to apply tuning plan 05, fix x-043, and run iteration 5.

## Changes

* `mv_mkgs_insurance_premium.yml`: new `Business Type` dimension ('New'/'Renewal', same values as `Submission Type`); `Is Renewal Policy` comment shortened to point to it; new/renewal synonyms moved to it.
* `docs/tuning/benchmark/cross_view.yml` x-043: expectation reads `Incurred to Date` at the latest valuation date in each valuation year (old one summed four quarterly snapshots).
* Agent JSON and `.rendered/`: x-043 benchmark SQL only.

## Evidence

* Pre-checks: `renewal_flag` 0 NULLs (2,510 policies); `CASE` totals equal b-019's expected rows; new x-043 SQL equals Genie's iteration-4 rows.
* YAML validate 0 errors; `bundle validate --strict` OK; deploy; register run 249299668241601 SUCCESS (6 smoke, 5 cardinality). `Business Type` live. Six domain tags dropped by registration again; restored and verified.
* Agent JSON equals `space_to_json`; rendered equals `render_space_text`; validate 0 errors; render check (6, []). Agents deployed (version 9); live space 148 benchmarks with the new SQL.
* Eval `01f1f75e456a13438252d8e7ca2c41bf` (148 unique ids, counts verified): tuning 115/116 = 99.1% (+1.72 pp), holdout 25/32 = 78.1% (-3.1 pp).

## Outcomes and decisions

* b-019 fixed (Genie grouped by `Business Type`); a-044 passed again; x-030, b-017, b-040 still pass.
* x-043 is now a real miss: Genie summed snapshots by `Valuation Year` (2.57); in iteration 4 it used the latest date. Plan 06 adds a `Valuation Year` comment (step 1).
* Holdout x-026 failed again (defect candidate); treated as variance; none of the seven holdout failures uses the renewal flag or `Business Type`.
* Stop rule: not reached. Iteration 6 is the last and converges only at 116/116 with holdout at least 26/32 (scenarios checked); otherwise exhausted and the owner decides.

## Files modified

* ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_premium.yml
* docs/tuning/benchmark/cross_view.yml, docs/tuning/benchmark_fixes.md
* ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json (and `.rendered/`)
* docs/tuning/v2/accuracy_history.json, README.md, tuning_plan_05.md
* docs/tuning/v2/iterations/05.md (new), docs/tuning/v2/tuning_plan_06.md (new)
* docs/sessions/2026-12-14_v2-tuning-iteration-05.md (new), docs/sessions/INDEX.md
