# Profile: hls_fde_dev.specialty_insurance.claim_valuations

* Rows: 22,274 | Size: 578,626 bytes | Files: 2 | Figures: exact
* Grain: one row per claim per valuation date | Primary key: `claim_id, valuation_date` (verified by pattern C, 0 duplicate keys) | Role: fact (periodic snapshot for development triangles)
* Update cadence: static batch; last data write 2026-12-12 12:24 UTC; 2 data commits, first 2026-12-12 12:24 UTC (new table in build 2). No clustering columns.

## Columns
| column | type | null_rate | distinct | uniqueness_ratio | role | comment |
|---|---|---|---|---|---|---|
| claim_id | string | 0.0 | 2940 | 0.132 | fk | FK to claims |
| policy_id | string | 0.0 | 1233 | 0.0554 | fk | FK to policies (always equals claims.policy_id, 0 mismatches) |
| valuation_date | date | 0.0 | 16 | 0.0007 | date | Quarter-ends from notification quarter, plus the as-of date |
| accident_year | int | 0.0 | 5 | 0.0002 | date | Year of loss |
| underwriting_year | int | 0.0 | 5 | 0.0002 | date | Policy year of account |
| development_months | int | 0.0 | 20 | 0.0009 | dimension | (year(valuation_date) - accident_year) * 12 + month(valuation_date) (0 mismatches) |
| paid_to_date | decimal(15,2) | 0.0 | 15159 | 0.6806 | measure (cumulative, semi-additive) | Cumulative gross paid |
| case_reserve | decimal(15,2) | 0.0 | 13320 | 0.598 | measure (snapshot) | Gross case reserve |
| ibnr_estimate | decimal(15,2) | 0.0 | 14020 | 0.6294 | measure (snapshot) | IBNER/IBNR held |
| incurred_to_date | decimal(15,2) | 0.0 | 15315 | 0.6876 | measure (cumulative) | paid_to_date + case_reserve |
| ri_recoverable_to_date | decimal(15,2) | 0.0 | 15313 | 0.6875 | measure (snapshot) | RI recoverable |
| net_incurred_to_date | decimal(15,2) | 0.0 | 14031 | 0.6299 | measure (cumulative) | Net incurred |
| claim_status_at_valuation | string | 0.0 | 3 | 0.0001 | dimension | Open / Closed / Reopened at valuation |

## Value distributions
* valuation_date (16): 2023-03-31 through 2026-09-30 quarter-ends (15 dates) plus 2026-12-10 (as-of date).
* development_months (20): 3 516, 6 1,245, 9 2,011, 12 2,794, 15/18/21/24 2,174 each, 27/30/33/36 1,285 each, 39/42/45/48 467 each, 51/54/57/60 1 each.
* accident_year: 2024 8,372, 2023 6,408, 2025 5,619, 2026 1,859, 2022 16. underwriting_year: 2023 10,352, 2024 7,234, 2025 3,476, 2026 696, 2022 516.
* claim_status_at_valuation: Open 13,582 (60.98%), Closed 8,246 (37.02%), Reopened 446 (2.0%).
* Amounts (min / max / avg USD): paid_to_date 0.00 / 4,118,052.47 / 919,272.90; case_reserve 0.00 / 4,676,753.96 / 239,724.05; ibnr 0.00 / 689,002.36 / 30,259.57; incurred_to_date 3,939.06 / 5,022,722.00 / 1,158,996.95; ri_recoverable_to_date 1,633.13 / 3,022,722.00 / 355,872.36; net_incurred_to_date 2,305.93 / 2,000,000.00 / 803,124.59.

## Keys and joins
| column | references | orphan_rate | verified_cardinality |
|---|---|---|---|
| claim_id | claims.claim_id | 0.0 | many_to_one (max 16 valuations per claim) |
| policy_id | policies.policy_id | 0.0 | many_to_one (max 95 rows per policy) |

## Coded values
* claim_status_at_valuation: Open, Closed, Reopened (comment-stated).
* development_months: development age in months from the start of the accident year (comment-stated; formula verified on every row).

## Lineage
upstream_tables 1, downstream_tables 1, entity_types 1, last_seen 2026-12-12 12:26 UTC (counts only).

## Usage
queries_30d 1, users_30d 1. Common join/filter columns: skipped (usage sample not diverse: 1 distinct query shape).

## Data quality flags
* Snapshot measures are not additive across valuation_date: aggregate at one valuation date (latest, or a chosen date), or by development_months for triangles.
* The latest valuation per claim equals the claims table for all 2,940 claims (incurred, paid and status: 0 mismatches), so claims is the current-diagonal view of this table.
* paid_to_date never decreases within a claim (0 decreases). incurred_to_date = paid_to_date + case_reserve on every row.
* The last valuation date (2026-12-10) is not a quarter-end: it is a partial-quarter diagonal. Age-to-age factors that use it mix a partial quarter.
* development_months 51-60 have 1 row each (one 2022 accident-year claim): the triangle tail is very thin.

## Materialization signals
* `fan_out`: many_to_one to claims and policies; reading claim or policy measures through this table repeats them per valuation row.
