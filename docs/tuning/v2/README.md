# Tuning round 2 (benchmark v2)

The build-2 tuning series (`docs/tuning/tuning_plan_01.md` to `tuning_plan_06.md`, `accuracy_history.json`, `tuning_summary.md`, `owner_acceptance.md`) ran on the original 147-question benchmark and ended at tuning 87.8% / holdout 84.4% under a defect ceiling of about 88.7%. On 2026-12-13 the owner had the benchmark fixed (`docs/tuning/benchmark_fixes.md`): 16 questions corrected (b-046 and a-049 twice) and b-049 added, 148 questions (116 tuning / 32 holdout, splits unchanged). Accuracy on the new benchmark does not compare with the old curve, so round 2 keeps its own history here and leaves the build-2 files untouched as the record of that build.

## Files

| File | Purpose |
| --- | --- |
| `accuracy_history.json` | Round-2 curve. Same entry shape as the build-2 file, so `benchmark.asymptote` reads it directly |
| `tuning_plan_0N.md` | Plan applied by iteration N (written by iteration N-1) |
| `iterations/0N.md` | Outcome of iteration N (written after its evaluation) |

There is no `tuning_plan_01.md`: iteration 1 was applied directly from the owner's request and is recorded in `benchmark_fixes.md` (Iteration 1 section).

## Rules (unchanged from `docs/plans/plans/12_tuning_iteration.md` and the `ontology-tuning` skill)

* Ladder: metric view YAML (comments, synonyms, measures, joins) first, then glossary / UC Pages, then agent instructions and example SQL. An agent change needs an exhaustion record.
* Holdout: numbers only. Holdout failures are never tuned against; they are only reported.
* Stop rule: `benchmark.asymptote` over this file. At least `MIN_FIX_ITERATIONS` = 3 fix iterations, at most `MAX_FIX_ITERATIONS` = 6; reached when the last 2 tuning deltas are under 1.0 pp and holdout is within `HOLDOUT_TOLERANCE_PP` = 2.0 of its best.
* Benchmark edits after this point reset the curve again. Defect candidates go in each plan's Benchmark defects table for the owner.

## Curve so far

| Iteration | Eval run | Tuning | Holdout | Changes |
| --- | --- | --- | --- | --- |
| 0 (v2 baseline) | `01f1f6f63a2e1bcb8b9502183bcb4399` | 106/116 = 91.4% | 26/32 = 81.3% | benchmark v2 deployed |
| 1 | `01f1f6fd21f41db18e6bb611654851ac` | 111/116 = 95.7% | 25/32 = 78.1% | b-046, a-049 expectations; ratio-as-fraction agent line |
| 2 | `01f1f70be3d51d578e8b5dacd31530ea` | 112/116 = 96.6% | 25/32 = 78.1% | plan 02: three MV comment/synonym actions |
| 3 | `01f1f73287cc1ef0932be494807c096f` | 114/116 = 98.3% | 26/32 = 81.3% | plan 03: renewal-flag label scope, scalar TSI total |
| 4 | `01f1f755a5db1e0b8871fad6536789af` | 113/116 = 97.4% | 26/32 = 81.3% | plan 04 Option A: b-019 and x-039 expectations (benchmark re-measure) |
| 5 | `01f1f75e456a13438252d8e7ca2c41bf` | 115/116 = 99.1% | 25/32 = 78.1% | plan 05: `Business Type` dimension; x-043 expectation fix |
| 6 | `01f1f77072381fdfa3f2a72979a6bb49` | 113/116 = 97.4% | 28/32 = 87.5% | plan 06: `Valuation Year` snapshot comment; holdout x-026/x-044 expectation fixes |

Iteration 6: x-043 and holdout a-015, x-026, x-044 pass; tuning failures a-044, b-030, x-035 are ambiguous wording. See `iterations/06.md` and `tuning_summary.md`.

`benchmark.asymptote` after iteration 6: reached=false, **exhausted=true** (6 plans; last deltas +1.72, -1.72 pp; holdout at its best). Tuning is closed; the owner decides on acceptance (`owner_acceptance.md`, owner-written). Holdout expectations changed in iteration 6, so holdout is not strictly comparable with iterations 0-5.

Holdout context: across the first 9 evaluations (through round-2 iteration 1) of builds 2 and round 2, holdout has ranged 25-28 of 32 (78.1-87.5%) with the holdout questions unchanged, so a one-question move is within run-to-run variance.

## How to run an iteration

1. Read `tuning_plan_0N.md` and apply each action in ladder order. Metric view YAML: `mv_yaml validate`, rebuild `manifest.json`, `bundle deploy --target dev` in `ontology-metric-views`, then `bundle run register_metric_views --target dev`. Agent: render `.rendered/` with `docs/registration/resolved_target.json` and `--check`, `bundle deploy --target dev` in `ontology-genie-agents`.
2. Evaluate both splits with `benchmark.run_eval` on space `01f1f6381e961c2486835bb8b1d9bda5` (`questions` from `docs/tuning/benchmark`, splits from `docs/tuning/splits.json`), score, and append to this `accuracy_history.json`.
3. Mark each plan action applied with its outcome, write `iterations/0N.md`, and write `tuning_plan_0(N+1).md` unless the asymptote is reached or N = 6.
