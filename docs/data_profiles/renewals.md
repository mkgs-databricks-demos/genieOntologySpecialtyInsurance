# Profile: hls_fde_dev.specialty_insurance.renewals

* Rows: 1,365 | Size: 31,254 bytes | Files: 1 | Figures: exact
* Grain: one row per expiring policy up for renewal | Primary key: `renewal_id` (verified by pattern C); `policy_id` is also unique (0 duplicates) | Role: fact (renewal pipeline)
* Update cadence: static batch; last data write 2026-12-12 12:25 UTC; 6 data commits since 2026-12-01. No clustering columns.

## Columns
| column | type | null_rate | distinct | uniqueness_ratio | role | comment |
|---|---|---|---|---|---|---|
| renewal_id | string | 0.0 | 1365 | 1.0 | key | Unique renewal identifier |
| policy_id | string | 0.0 | 1365 | 1.0 | fk | Expiring policy |
| renewal_date | date | 0.0 | 815 | 0.5971 | date | = expiry_date of the expiring policy (0 mismatches) |
| prior_gwp | decimal(15,2) | 0.0 | 1365 | 1.0 | measure | Expiring GWP |
| quoted_gwp | decimal(15,2) | 0.0 | 1365 | 1.0 | measure | Quoted renewal GWP |
| rate_change_pct | decimal(5,2) | 0.0 | 1038 | 0.7604 | measure (percent, weight by prior_gwp) | Risk-adjusted rate change |
| loss_ratio_prior_3yr | decimal(5,4) | 0.0 | 1008 | 0.7385 | measure (ratio, non-additive) | Expiring policy loss ratio |
| exposure_change_pct | decimal(5,2) | 0.0 | 885 | 0.6484 | measure (percent, weight by prior_gwp) | Exposure change |
| renewal_status | string | 0.0 | 4 | 0.0029 | dimension | Quoted / Bound / Declined / Lost to Competitor |
| competing_carrier | string | 0.707 | 12 | 0.0088 | dimension | Competing market (real market names, competitors only) |
| broker_recommendation | string | 0.0 | 3 | 0.0022 | dimension | Renew / Shop / Restructure |

## Value distributions
* renewal_status: Bound 607 (44.47%), Lost to Competitor 343 (25.13%), Declined 306 (22.42%), Quoted 109 (7.99%).
* competing_carrier: NULL 965 (70.7%); Beazley 39, Chubb 38, Allianz Global Corporate & Specialty 36, Munich Re Specialty 36, MS Amlin 34, Zurich Insurance Group 34, AXA XL 34, Lloyds Syndicate 2001 32, Swiss Re Corporate Solutions 32, Lloyds Syndicate 4472 31, Berkshire Hathaway Specialty 29, Tokio Marine Kiln 25.
* broker_recommendation: Renew 670 (49.08%), Shop 426 (31.21%), Restructure 269 (19.71%).
* renewal_date 2023-12-13 .. 2027-03-08.
* min / max / avg: prior_gwp 52,100.26 / 4,995,872.10 / 2,502,257.81; quoted_gwp 52,730.28 / 5,963,653.23 / 2,631,673.92; rate_change_pct -9.99 / 14.99 / 2.52; exposure_change_pct -4.98 / 9.99 / 2.64; loss_ratio_prior_3yr 0.0000 / 4.0198 / 0.66.

## Keys and joins
| column | references | orphan_rate | verified_cardinality |
|---|---|---|---|
| policy_id | policies.policy_id | 0.0 | one_to_one |

## Coded values
* renewal_status: Quoted (renewal date still ahead), Bound, Declined, Lost to Competitor (comment-stated). Lost to Competitor rows always have competing_carrier (0 exceptions).
* broker_recommendation: Renew, Shop, Restructure (meaning: not confirmed beyond the column comment).

## Lineage
upstream_tables 2, downstream_tables 6, entity_types 3, last_seen 2026-12-12 12:25 UTC (counts only).

## Usage
queries_30d 14, users_30d 1. Usage sample has 14 distinct query shapes; filter columns in 2+ shapes: `renewal_status` (3). No join column reached 2 shapes.

## Data quality flags
* loss_ratio_prior_3yr max 4.0198 (402%): high outliers; aggregate as a premium-weighted ratio, never avg.
* 109 renewals are still Quoted (future renewal dates up to 2027-03-08): exclude them from retention denominators (decided = Bound + Declined + Lost to Competitor).
* No column links a renewal to its successor policy; policies.renewal_flag (1,514 true) does not reconcile to Bound renewals (607).

## Materialization signals
* `filter_columns`: renewal_status.
