# Data Model Summary — mkgs_insurance

Produced by build session `04` (wave `1`). All figures exact (every table is under 10M rows). Read-only SQL only.

## Tables
| table | rows | grain | primary_key | role | profile |
|---|---|---|---|---|---|
| hls_fde_dev.specialty_insurance.policies | 2,464 | intended one row per policy; not unique (7 policy_id values repeat 305-353 times) | none verified (policy_id has 186 distinct values) | dimension (with premium measures) | [policies](policies.md) |
| hls_fde_dev.specialty_insurance.claims | 3,201 | one row per claim | claim_id | fact | [claims](claims.md) |
| hls_fde_dev.specialty_insurance.exposures | 3,285 | one row per insured asset exposure | exposure_id | fact | [exposures](exposures.md) |
| hls_fde_dev.specialty_insurance.renewals | 1,694 | one row per renewal | renewal_id | fact | [renewals](renewals.md) |

Star schema: `policies` is the hub; `claims`, `exposures` and `renewals` each join to it on `policy_id`. No fact-to-fact join keys exist other than `policy_id` (fact-to-fact through `policy_id` is many_to_many by design and must not be modeled as a join).

## Entity-relationship diagram
```mermaid
erDiagram
  POLICIES }o--o{ CLAIMS : "policy_id = policy_id (many_to_many today; intended one-to-many)"
  POLICIES }o--o{ EXPOSURES : "policy_id = policy_id (many_to_many today; intended one-to-many)"
  POLICIES }o--o{ RENEWALS : "policy_id = policy_id (many_to_many today; intended one-to-many)"
```

## Joins
| left | right | keys | verified_cardinality | orphan_rate | query_used |
|---|---|---|---|---|---|
| hls_fde_dev.specialty_insurance.claims | hls_fde_dev.specialty_insurance.policies | policy_id = policy_id | many_to_many | 0.0 | WITH l AS (SELECT policy_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.claims GROUP BY policy_id), r AS (SELECT policy_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.policies GROUP BY policy_id) SELECT max(l.n) AS max_left_rows_per_key, max(r.n) AS max_right_rows_per_key, count(*) AS matched_keys FROM l JOIN r ON l.k = r.k |
| hls_fde_dev.specialty_insurance.exposures | hls_fde_dev.specialty_insurance.policies | policy_id = policy_id | many_to_many | 0.0 | WITH l AS (SELECT policy_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.exposures GROUP BY policy_id), r AS (SELECT policy_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.policies GROUP BY policy_id) SELECT max(l.n) AS max_left_rows_per_key, max(r.n) AS max_right_rows_per_key, count(*) AS matched_keys FROM l JOIN r ON l.k = r.k |
| hls_fde_dev.specialty_insurance.renewals | hls_fde_dev.specialty_insurance.policies | policy_id = policy_id | many_to_many | 0.0 | WITH l AS (SELECT policy_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.renewals GROUP BY policy_id), r AS (SELECT policy_id AS k, count(*) AS n FROM hls_fde_dev.specialty_insurance.policies GROUP BY policy_id) SELECT max(l.n) AS max_left_rows_per_key, max(r.n) AS max_right_rows_per_key, count(*) AS matched_keys FROM l JOIN r ON l.k = r.k |

Pattern G results (`max_left_rows_per_key`, `max_right_rows_per_key`, `matched_keys`): claims 551, 353, 110; exposures 552, 353, 152; renewals 246, 353, 133. Right side > 1 on every join, so each is `many_to_many` (swapping sides does not help: both sides exceed 1).

Unreferenced right keys (pattern D2, distinct `policies.policy_id` = 186):

| left | unreferenced policy keys | unreferenced_rate |
|---|---|---|
| claims | 76 | 0.4086 |
| exposures | 34 | 0.1828 |
| renewals | 53 | 0.2849 |

Fan-out today: claims JOIN policies = 956,820 rows (from 3,201), exposures = 984,675 (from 3,285), renewals = 513,039 (from 1,694). Rows of each fact that hit a duplicated policy_id: claims 2,929, exposures 3,005, renewals 1,568.

Evidence that the intended model is many_to_one: on the 179 policy_id values with exactly one policies row, all 272 linked claims have `loss_date` within `inception_date`..`expiry_date`, and all 126 linked renewals have `renewal_date = expiry_date` and `prior_gwp = gwp`.

## Materialization candidates
| table_or_join | signals | suggested dimensions | note |
|---|---|---|---|
| claims -> policies | fan_out (many_to_many) | line_of_business, sub_line | Do not join until policies grain is fixed; claim-only measures need no join |
| exposures -> policies | fan_out (many_to_many) | line_of_business, sub_line | Premium to Sum Insured Rate needs this join |
| renewals -> policies | fan_out (many_to_many) | line_of_business | Renewal KPIs are computable from renewals alone |
| all 4 tables | hot_table (tie at 1 query each in 30 days) | — | weak signal; no large_table (all < 10M rows); no multi_join (no KPI in 02_kpi_definitions.md needs 3+ tables) |

## Data quality flags
| table | column | issue | impact on metric views |
|---|---|---|---|
| policies | policy_id | Not unique: 179 keys with 1 row, 7 keys with 305-353 rows (2,285 rows); no unique column combination found | Joins to policies are many_to_many; never set `rely.at_most_one_match`; any measure over a fact joined to policies double counts. Policy-level counts must use count(DISTINCT policy_id) or be treated as row counts. Fix upstream (synthetic data generator) and re-run this EDA |
| policies | line_of_business | 1 policy_id maps to 2 lines of business | Same root cause as above |
| policies | retention_ratio | Per-row ratio (= nwp / gwp exactly) | Recompute as sum(nwp) / sum(gwp) |
| policies | currency | Original currency code; amounts are USD | Do not convert with it; dimension only |
| claims | incurred_amount | Equals paid + reserve only on Closed claims (1,309 of 3,201); 1,525 above, 367 below; never paid + reserve + IBNR | Use incurred_amount as stored; do not define it as paid + reserve |
| renewals | competing_carrier | 12.51% null | Keep null as a separate bucket |
| renewals | rate_change_pct, exposure_change_pct | Percentage points (-9.99..14.98, -5..10) | Weight by prior_gwp; do not sum |
| exposures | territory | Mixed granularity labels | Label only, not a hierarchy |

## Not available
* Declared PK/FK constraints: none in `information_schema.table_constraints` for any table (query succeeded, 0 rows).
* Usage join/filter column extraction: skipped for every table (1 distinct query shape in 30 days).
* System tables `system.access.table_lineage` and `system.query.history` were readable; no fallback needed.
