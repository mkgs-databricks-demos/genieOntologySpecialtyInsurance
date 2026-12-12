# Profile: hls_fde_dev.specialty_insurance.claims

* Rows: 2,940 | Size: 90,352 bytes | Files: 1 | Figures: exact
* Grain: one row per claim (current snapshot at the as-of date) | Primary key: `claim_id` (verified by pattern C, 0 duplicate keys) | Role: fact
* Update cadence: static batch; last data write 2026-12-12 12:24 UTC; 6 data commits since 2026-12-01. No clustering columns.

## Columns
| column | type | null_rate | distinct | uniqueness_ratio | role | comment |
|---|---|---|---|---|---|---|
| claim_id | string | 0.0 | 2940 | 1.0 | key | Unique claim identifier |
| policy_id | string | 0.0 | 1233 | 0.4194 | fk | FK to policies |
| loss_date | date | 0.0 | 1207 | 0.4105 | date | Loss event date |
| notification_date | date | 0.0 | 1191 | 0.4051 | date | Notification date |
| accident_year | int | 0.0 | 5 | 0.0017 | date | year(loss_date) (0 mismatches) |
| underwriting_year | int | 0.0 | 5 | 0.0017 | date | Policy year of account (equals policies.underwriting_year, 0 mismatches) |
| claim_status | string | 0.0 | 3 | 0.001 | dimension | Open / Closed / Reopened |
| incurred_amount | decimal(15,2) | 0.0 | 2939 | 0.9997 | measure | Gross incurred = paid + reserve |
| paid_amount | decimal(15,2) | 0.0 | 2897 | 0.9854 | measure | Gross paid to date |
| reserve_amount | decimal(15,2) | 0.0 | 1346 | 0.4578 | measure | Gross case reserve (0 when Closed) |
| ibnr_estimate | decimal(15,2) | 0.0 | 1376 | 0.468 | measure | IBNER/IBNR held (0 when Closed) |
| ri_recoverable | decimal(15,2) | 0.0 | 2940 | 1.0 | measure | RI recoverable on incurred |
| net_incurred | decimal(15,2) | 0.0 | 2711 | 0.9221 | measure | incurred - ri_recoverable |
| loss_type | string | 0.0 | 15 | 0.0051 | dimension | Loss event category |
| adjuster_name | string | 0.0 | 5 | 0.0017 | dimension | Loss adjuster firm; reference label |
| severity | string | 0.0 | 4 | 0.0014 | dimension | Band by ultimate gross amount |

## Value distributions
* claim_status: Closed 1,565 (53.23%), Open 1,289 (43.84%), Reopened 86 (2.93%).
* severity: High 1,213 (41.26%), Medium 1,025 (34.86%), Low 570 (19.39%), Catastrophic 132 (4.49%).
* accident_year: 2025 889, 2024 818, 2026 766, 2023 466, 2022 1. underwriting_year: 2024 887, 2023 837, 2025 804, 2026 377, 2022 35.
* loss_type (15): Weather Damage 313, Grounding 287, Cargo Loss 278, Piracy 276, Hull Damage 274, Collision 265, Delay 160, Design Defect 145, Third Party Injury 144, Passenger Liability 141, Ground Damage 138, Property Damage 137, Environmental Spill 134, Aircraft Damage 127, Third Party Liability 121.
* adjuster_name: Crawford & Co 618, Charles Taylor 606, McLarens 581, Sedgwick 570, Cunningham Lindsey 565.
* Dates: loss 2022-12-13 .. 2026-12-09; notification 2023-01-14 .. 2026-12-10.
* Amounts (min / max / avg USD): incurred 3,939.06 / 4,737,862.14 / 1,131,914.89; paid 0.00 / 4,118,052.47 / 984,505.59; reserve 0.00 / 4,676,753.96 / 147,409.29; ibnr 0.00 / 689,002.36 / 18,250.75; ri_recoverable 1,633.13 / 2,737,862.14 / 343,132.41; net_incurred 2,305.93 / 2,000,000.00 / 788,782.48.

## Keys and joins
| column | references | orphan_rate | verified_cardinality |
|---|---|---|---|
| policy_id | policies.policy_id | 0.0 | many_to_one (max 9 claims per policy) |
| claim_id | referenced by claim_valuations.claim_id | n/a | many_to_one from claim_valuations |

## Coded values
* claim_status: Open, Closed, Reopened (status as of the as-of date, comment-stated). Closed claims all have reserve_amount = 0 and ibnr_estimate = 0 (0 exceptions).
* severity: Low < 250K, Medium < 1M, High < 3M, Catastrophic above (bands by ultimate gross amount, per column comment).

## Lineage
upstream_tables 3, downstream_tables 2, entity_types 2, last_seen 2026-12-12 12:26 UTC (counts only).

## Usage
queries_30d 17, users_30d 2. Usage sample has 17 distinct query shapes; filter columns in 2+ shapes: `claim_status` (2). No join column reached 2 shapes.

## Data quality flags
* Identities hold on every row: incurred = paid + reserve; net_incurred = incurred - ri_recoverable; notification_date >= loss_date; loss_date within the policy period (0 exceptions each).
* net_incurred max is exactly 2,000,000.00: net appears capped, consistent with an excess-of-loss retention (not confirmed by a source).
* accident_year 2022 has 1 claim and underwriting_year 2022 has 35: thin partial year.
* "Open claim count" should filter claim_status = 'Open' (1,289); Open + Reopened = 1,375. State which one a measure counts.

## Materialization signals
* `hot_table`: tied top-2 by queries_30d (17, with policies).
* `filter_columns`: claim_status.
* `fan_out`: one side of the many_to_one join from claim_valuations (claim amounts repeat per valuation row).
