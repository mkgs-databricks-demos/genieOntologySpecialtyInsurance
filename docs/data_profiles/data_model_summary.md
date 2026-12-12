# Data Model Summary — mkgs_insurance

All figures exact (every table is under 10M rows). Read-only SQL on the warehouse/serverless compute, 2026-12-12. Source schema `hls_fde_dev.specialty_insurance`, as-of date 2026-12-10 (latest inception, received and valuation date).

## Tables
| table | rows | grain | primary_key | role | profile |
|---|---|---|---|---|---|
| hls_fde_dev.specialty_insurance.policies | 2510 | one row per policy | policy_id | dimension + premium fact | [policies](policies.md) |
| hls_fde_dev.specialty_insurance.submissions | 8750 | one row per broker submission | submission_id | fact | [submissions](submissions.md) |
| hls_fde_dev.specialty_insurance.claims | 2940 | one row per claim (as-of snapshot) | claim_id | fact | [claims](claims.md) |
| hls_fde_dev.specialty_insurance.claim_valuations | 22274 | one row per claim per valuation date | claim_id, valuation_date | fact (periodic snapshot) | [claim_valuations](claim_valuations.md) |
| hls_fde_dev.specialty_insurance.renewals | 1365 | one row per expiring policy up for renewal | renewal_id (policy_id also unique) | fact | [renewals](renewals.md) |
| hls_fde_dev.specialty_insurance.exposures | 3504 | one row per insured asset on a policy | exposure_id | fact | [exposures](exposures.md) |

## Entity-relationship diagram
```mermaid
erDiagram
  POLICIES ||--o{ CLAIMS : "policy_id = policy_id"
  CLAIMS ||--|{ CLAIM_VALUATIONS : "claim_id = claim_id"
  POLICIES ||--o{ CLAIM_VALUATIONS : "policy_id = policy_id"
  POLICIES ||--o{ EXPOSURES : "policy_id = policy_id"
  POLICIES ||--o| RENEWALS : "policy_id = policy_id"
  POLICIES ||--o| SUBMISSIONS : "policy_id = policy_id (Bound only)"
```

## Joins
| left | right | keys | verified_cardinality | orphan_rate | query_used |
|---|---|---|---|---|---|
| hls_fde_dev.specialty_insurance.claims | hls_fde_dev.specialty_insurance.policies | policy_id = policy_id | many_to_one | 0.0 | WITH l AS (SELECT policy_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.claims WHERE policy_id IS NOT NULL GROUP BY policy_id), r AS (SELECT policy_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.policies GROUP BY policy_id) SELECT max(l.n) AS max_left_rows_per_key, max(r.n) AS max_right_rows_per_key, count(*) AS matched_keys FROM l JOIN r ON l.k = r.k -- result 9, 1, 1233 |
| hls_fde_dev.specialty_insurance.claim_valuations | hls_fde_dev.specialty_insurance.claims | claim_id = claim_id | many_to_one | 0.0 | WITH l AS (SELECT claim_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.claim_valuations WHERE claim_id IS NOT NULL GROUP BY claim_id), r AS (SELECT claim_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.claims GROUP BY claim_id) SELECT max(l.n) AS max_left_rows_per_key, max(r.n) AS max_right_rows_per_key, count(*) AS matched_keys FROM l JOIN r ON l.k = r.k -- result 16, 1, 2940 |
| hls_fde_dev.specialty_insurance.claim_valuations | hls_fde_dev.specialty_insurance.policies | policy_id = policy_id | many_to_one | 0.0 | WITH l AS (SELECT policy_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.claim_valuations WHERE policy_id IS NOT NULL GROUP BY policy_id), r AS (SELECT policy_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.policies GROUP BY policy_id) SELECT max(l.n) AS max_left_rows_per_key, max(r.n) AS max_right_rows_per_key, count(*) AS matched_keys FROM l JOIN r ON l.k = r.k -- result 95, 1, 1233 |
| hls_fde_dev.specialty_insurance.exposures | hls_fde_dev.specialty_insurance.policies | policy_id = policy_id | many_to_one | 0.0 | WITH l AS (SELECT policy_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.exposures WHERE policy_id IS NOT NULL GROUP BY policy_id), r AS (SELECT policy_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.policies GROUP BY policy_id) SELECT max(l.n) AS max_left_rows_per_key, max(r.n) AS max_right_rows_per_key, count(*) AS matched_keys FROM l JOIN r ON l.k = r.k -- result 5, 1, 1995 |
| hls_fde_dev.specialty_insurance.renewals | hls_fde_dev.specialty_insurance.policies | policy_id = policy_id | one_to_one | 0.0 | WITH l AS (SELECT policy_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.renewals WHERE policy_id IS NOT NULL GROUP BY policy_id), r AS (SELECT policy_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.policies GROUP BY policy_id) SELECT max(l.n) AS max_left_rows_per_key, max(r.n) AS max_right_rows_per_key, count(*) AS matched_keys FROM l JOIN r ON l.k = r.k -- result 1, 1, 1365 |
| hls_fde_dev.specialty_insurance.submissions | hls_fde_dev.specialty_insurance.policies | policy_id = policy_id | one_to_one | 0.0 | WITH l AS (SELECT policy_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.submissions WHERE policy_id IS NOT NULL GROUP BY policy_id), r AS (SELECT policy_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.policies GROUP BY policy_id) SELECT max(l.n) AS max_left_rows_per_key, max(r.n) AS max_right_rows_per_key, count(*) AS matched_keys FROM l JOIN r ON l.k = r.k -- result 1, 1, 2510 |

Orphan rates: share of non-null left keys with no right match (pattern D). Unreferenced right keys (pattern D2): policies without claims 1,277 / 2,510 (0.5088); without claim_valuations 1,277 (0.5088); without exposures 515 (0.2052); without a renewal row 1,145 (0.4562); without a bound submission 0 (0.0); claims without valuations 0 (0.0).

Cross-table notes:
* Star around `policies`: every fact joins many_to_one (or one_to_one) to `policies` on `policy_id`, so line, class, writing entity, broker, underwriter, country and underwriting year can be joined dimensions for every fact view. All joins can use `rely.at_most_one_match` (exact checks, right key unique).
* `claim_valuations.policy_id` always equals the parent claim's `policy_id` (0 mismatches); `claims.underwriting_year` always equals the policy's (0 mismatches).
* `claims` equals the latest `claim_valuations` row per claim (incurred, paid, status: 0 mismatches over 2,940 claims).
* `submissions.policy_id` is set only on Bound submissions (2,510 rows, 28.69%); the join is one_to_one on those rows. Use a LEFT join from submissions to keep the full funnel.
* Loss ratio needs claims (numerator) and policies (earned premium denominator) aggregated separately at a shared grain (policy attributes or underwriting_year); joining policies into claims and summing earned_premium double counts (up to 9 claims per policy).
* No KPI row in `docs/research/02_kpi_definitions.md` (KPI table rows read) needs 3 or more tables; the largest is 2 (claims + policies).
* No link from a renewal row to the successor policy; `policies.renewal_flag` (1,514 true) does not reconcile with Bound renewals (607).

## Materialization candidates
| table_or_join | signals | suggested dimensions | note |
|---|---|---|---|
| hls_fde_dev.specialty_insurance.policies | hot_table, fan_out | line_of_business, sub_line, writing_entity, underwriting_year, broker_name | Premium view; tied top-2 by queries_30d (17) |
| hls_fde_dev.specialty_insurance.claims | hot_table, filter_columns, fan_out | claim_status, accident_year, underwriting_year, line_of_business (via policies), severity | tied top-2 by queries_30d (17); claim_status in WHERE of 2 shapes |
| claims -> policies | fan_out | line_of_business, sub_line, underwriting_year | read from the policy side it repeats premium per claim |
| claim_valuations -> claims / policies | fan_out | accident_year, underwriting_year, development_months, valuation_date | snapshot measures are not additive across valuation_date |
| exposures -> policies | fan_out | asset_type, territory, line_of_business | premium repeats per exposure |
| hls_fde_dev.specialty_insurance.renewals | filter_columns | renewal_status, broker_recommendation | renewal_status in WHERE of 3 shapes |

No `large_table` (largest 22,274 rows) and no `multi_join` signal.

## Data quality flags
| table | column | issue | impact on metric views |
|---|---|---|---|
| policies | nwp | 4 rows differ from gwp - ceded_premium by 0.01 USD | none; use nwp as stored |
| policies | underwriting_year | 2022 is partial (36 policies) | note thin year in comments |
| policies | retention_ratio | row-level ratio | measure as sum(nwp)/sum(gwp), never avg |
| submissions | policy_id | 71.31% null by design (unbound) | LEFT join; count submissions from submissions |
| submissions | quoted_gwp | 31.78% null (no quote) | quote ratio numerator = count(quoted_gwp IS NOT NULL) |
| claims | claim_status | Open 1,289; Reopened 86 | define whether Open claim count includes Reopened |
| claims | net_incurred | max exactly 2,000,000.00 (looks capped, not confirmed) | describe as net of RI; do not assume uncapped |
| claim_valuations | valuation_date | last date 2026-12-10 is not a quarter-end | triangles: flag partial latest diagonal |
| claim_valuations | development_months | ages 51-60 have 1 row each | thin tail; filter or note |
| claim_valuations | amounts | snapshot / cumulative | aggregate at one valuation_date or by development age |
| renewals | loss_ratio_prior_3yr | max 4.0198 | weighted ratio, never avg |
| renewals | renewal_status | 109 still Quoted | exclude Quoted from retention denominator |
| renewals | competing_carrier | 70.7% null by design | treat null as no competitor named |
| exposures | policy_id | 20.52% of policies have no exposures | policy counts through exposures are lower |
| policies, exposures | facility_name, asset_name | sensitive by name rule (values withheld) | dimension allowed; profiles show no values |

## Not available
None. `system.access.table_lineage` and `system.query.history` were readable; declared UC constraints: none on any table (information_schema.table_constraints returned 0 rows).
