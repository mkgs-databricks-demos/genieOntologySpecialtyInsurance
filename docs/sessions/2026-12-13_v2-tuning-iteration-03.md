# Benchmark v2 — tuning iteration 3 (2026-12-13)

## Request

Owner asked to apply tuning plan 03 and run iteration 3. Iteration-2 commit 11bf491 was still local (branch ahead 1); this session's commit sits on top of it.

## Changes

* `mv_mkgs_insurance_premium.yml` `Is Renewal Policy`: boolean for a single-view breakdown; 'New'/'Renewal' when compared with `Submission Type`; aggregate each view by its own classification.
* `mv_mkgs_insurance_exposure.yml` `Total Sum Insured`: one scalar COALESCE total for a single filtered policy, no Policy ID grouping.

## Evidence

* Pre-check: `Submission Type` = 'New', 'Renewal'. YAML validate 0 errors; `bundle validate --strict` OK; deploy; register run 836204511404369 SUCCESS (6 smoke, 5 cardinality). Comments verified live.
* Registration dropped all six `mkgs_insurance` tags again; restored and verified the six exact assignments.
* Eval `01f1f73287cc1ef0932be494807c096f`: 148 unique ids; independent counts match. Tuning 114/116 = 98.3% (+1.72 pp); holdout 26/32 = 81.3% (+3.1 pp, round-2 best).
* Fixed a-049, x-030, x-035, b-031 (holdout). Regressed b-019.

## Root cause / decision

b-019 and x-030 encode the same new-vs-renewal split differently (boolean vs 'New'/'Renewal'). Two runs show the comment can satisfy only one. Plan 04 recommends the owner align b-019's expectation (Option A) and drop the extra `uw_year` column from x-039, or re-measure unchanged (Option B). `benchmark.asymptote`: not reached (last delta 1.72 pp > 1.0; minimum iterations met; holdout gap 0).

## Files modified

* ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_premium.yml
* ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_exposure.yml
* docs/tuning/v2/accuracy_history.json
* docs/tuning/v2/README.md
* docs/tuning/v2/tuning_plan_03.md
* docs/tuning/v2/iterations/03.md (new)
* docs/tuning/v2/tuning_plan_04.md (new)
* docs/sessions/2026-12-13_v2-tuning-iteration-03.md (new)
* docs/sessions/INDEX.md
