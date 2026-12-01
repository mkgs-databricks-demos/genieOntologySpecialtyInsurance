# Profile: hls_fde_dev.specialty_insurance.renewals

* Rows: 1,694 | Size: 34,139 bytes | Files: 1 | Figures: exact
* Grain: one row per renewal | Primary key: renewal_id (verified by pattern C: 0 duplicate keys) | Role: fact
* Update cadence: static (synthetic load; 2 data commits, `CREATE OR REPLACE TABLE` + `WRITE`), last write 2026-12-01 (DESCRIBE HISTORY)
* Table comment: "Renewal pipeline for specialty insurance policies. Tracks rate changes, loss history, and competitive dynamics."
* No clustering or partition columns. No declared constraints.

## Columns
| column | type | null_rate | distinct | uniqueness_ratio | role (key, fk, measure, dimension, date, text) | comment |
|---|---|---|---|---|---|---|
| renewal_id | string | 0.0 | 1,694 | 1.0 | key | Unique renewal identifier |
| policy_id | string | 0.0 | 133 | 0.0785 | fk | Foreign key to the expiring policy |
| renewal_date | date | 0.0 | 1,014 | 0.5986 | date | Target renewal date |
| prior_gwp | decimal(15,2) | 0.0 | 1,694 | 1.0 | measure | GWP of the expiring policy in USD |
| quoted_gwp | decimal(15,2) | 0.0 | 1,694 | 1.0 | measure | Quoted renewal GWP in USD |
| rate_change_pct | decimal(5,2) | 0.0 | 1,243 | 0.7338 | measure (percent, non-additive) | Rate change % vs prior year |
| loss_ratio_prior_3yr | decimal(5,4) | 0.0 | 1,452 | 0.8571 | measure (ratio, non-additive) | Loss ratio over prior 3 years |
| exposure_change_pct | decimal(5,2) | 0.0 | 1,014 | 0.5986 | measure (percent, non-additive) | Change in exposure vs prior year |
| renewal_status | string | 0.0 | 4 | 0.0024 | dimension | Quoted, Bound, Declined, Lost to Competitor |
| competing_carrier | string | 0.1251 | 3 | 0.0018 | dimension | Primary competing carrier if known |
| broker_recommendation | string | 0.0 | 3 | 0.0018 | dimension | Renew, Shop, Restructure |

## Value distributions
* renewal_status: Bound 783 (46.22%), Quoted 628 (37.07%), Lost to Competitor 243 (14.34%), Declined 40 (2.36%)
* competing_carrier: Munich Re Specialty 593 (35.01%), Swiss Re Corporate 485 (28.63%), AXA XL 404 (23.85%), null 212 (12.51%)
* broker_recommendation: Renew 862 (50.89%), Shop 664 (39.20%), Restructure 168 (9.92%)
* renewal_date: 2023-01-01 .. 2026-12-30
* prior_gwp: 53,946.70 .. 4,996,837.38 (avg 2,472,559.35)
* quoted_gwp: 45,912.69 .. 5,728,486.23 (avg 2,538,055.82)
* rate_change_pct: -9.99 .. 14.98 (avg 2.7074): percentage points (5 = 5%), not a fraction
* loss_ratio_prior_3yr: 0.3001 .. 0.7990 (avg 0.5509): fraction
* exposure_change_pct: -5.00 .. 10.00 (avg 2.6866): percentage points

## Keys and joins
| column | references | orphan_rate | verified_cardinality |
|---|---|---|---|
| policy_id | hls_fde_dev.specialty_insurance.policies.policy_id | 0.0 | many_to_many (policies.policy_id is not unique; see data_model_summary.md) |

## Coded values
* renewal_status: Bound 783, Quoted 628, Lost to Competitor 243, Declined 40 (meaning: from column comment; `Bound` is the likely renewed value for retention KPIs, meaning not confirmed by a source)
* broker_recommendation: Renew 862, Shop 664, Restructure 168 (meaning: from column comment)

## Lineage
upstream_tables 1, downstream_tables 0, entity_types 1, last_seen 2026-12-01 (90 days, counts only).

## Usage
queries_30d 1, users_30d 1. Common join/filter columns: skipped (usage sample not diverse: 1 distinct query shapes).

## Data quality flags
* Joining to `policies` fans out (1,694 renewals become 513,039 rows) because of the policies duplicate grain.
* On the 179 uniquely keyed policies, all 126 linked renewals have `renewal_date = policies.expiry_date` and `prior_gwp = policies.gwp`, so renewals is designed to point at the expiring policy row.
* `competing_carrier` null on 12.51% of rows (column comment: "if known"); meaning of null not confirmed, so keep it as a separate `Unknown` bucket.
* Ratio/percent columns must be weighted (e.g. by prior_gwp), never summed.

## Materialization signals
* `fan_out`: renewals -> policies is many_to_many at present.
* `hot_table`: tie across all source tables (weak signal).
