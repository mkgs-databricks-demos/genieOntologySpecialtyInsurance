# Profile: hls_fde_dev.specialty_insurance.policies

* Rows: 2,510 | Size: 93,402 bytes | Files: 1 | Figures: exact
* Grain: one row per policy | Primary key: `policy_id` (verified by pattern C, 0 duplicate keys) | Role: dimension (conformed policy dimension) and premium fact
* Update cadence: static batch (synthetic generator, full `CREATE OR REPLACE` + `WRITE`); last data write 2026-12-12 12:24 UTC; 6 data commits since 2026-12-01 (DESCRIBE HISTORY, maintenance ops ignored). No clustering columns.

## Columns
| column | type | null_rate | distinct | uniqueness_ratio | role | comment |
|---|---|---|---|---|---|---|
| policy_id | string | 0.0 | 2510 | 1.0 | key | Unique policy identifier |
| cedant_name | string | 0.0 | 24 | 0.0096 | dimension | Insured name; reference label (24 values, avg len 21.7) |
| facility_name | string | 0.0 | 120 | 0.0478 | dimension | Facility / program; sensitive (values withheld): `name` token, 120 distinct, avg len 32.7 |
| line_of_business | string | 0.0 | 3 | 0.0012 | dimension | Marine, Aviation, Construction |
| sub_line | string | 0.0 | 15 | 0.006 | dimension | Class within line |
| writing_entity | string | 0.0 | 4 | 0.0016 | dimension | Group writing entity |
| underwriting_year | int | 0.0 | 5 | 0.002 | date | Year of account = year(inception_date) (0 mismatches) |
| inception_date | date | 0.0 | 1184 | 0.4717 | date | Policy inception |
| expiry_date | date | 0.0 | 1184 | 0.4717 | date | Inception + 365 days |
| cancellation_date | date | 0.9506 | 119 | 0.0474 | date | Set only for Cancelled policies |
| gwp | decimal(15,2) | 0.0 | 2510 | 1.0 | measure | Gross written premium USD |
| nwp | decimal(15,2) | 0.0 | 2510 | 1.0 | measure | Net written premium USD |
| ceded_premium | decimal(15,2) | 0.0 | 2510 | 1.0 | measure | Quota share ceded premium USD |
| retention_ratio | decimal(5,4) | 0.0 | 1774 | 0.7068 | measure (ratio, non-additive) | NWP / GWP |
| earned_premium | decimal(15,2) | 0.0 | 2510 | 1.0 | measure | Gross earned to as-of date |
| brokerage_commission | decimal(15,2) | 0.0 | 2510 | 1.0 | measure | Acquisition cost USD |
| other_uw_expenses | decimal(15,2) | 0.0 | 2510 | 1.0 | measure | Other UW expenses USD |
| currency | string | 0.0 | 4 | 0.0016 | dimension | Original currency (amounts in USD) |
| country_code | string | 0.0 | 6 | 0.0024 | dimension | Country of risk |
| broker_name | string | 0.0 | 6 | 0.0024 | dimension | Placing broker; reference label |
| underwriter_name | string | 0.0 | 8 | 0.0032 | dimension | Underwriter; reference label |
| policy_status | string | 0.0 | 3 | 0.0012 | dimension | Active / Expired / Cancelled as of as-of date |
| renewal_flag | boolean | 0.0 | 2 | 0.0008 | dimension | True if policy renewed a prior policy |

## Value distributions
* line_of_business: Marine 1,261 (50.24%), Construction 643 (25.62%), Aviation 606 (24.14%).
* sub_line: Offshore Energy 276, Hull 257, Marine Liability 256, P&I 247, Cargo 225, Space 145, Delay in Start-Up 138, Surety 133, Environmental 131, General Aviation 127, CAR/EAR 125, Professional Indemnity 116, Airlines 113, Aerospace Products 113, Airport Liability 108.
* writing_entity: Company Europe SE 647, Company Specialty Inc 629, Company Insurance UK Ltd 626, Company Syndicate 1234 608.
* underwriting_year: 2023 628, 2024 624, 2026 617, 2025 605, 2022 36.
* currency: USD 997, GBP 760, EUR 495, JPY 258. country_code: GB 732, US 510, DE 381, NO 377, JP 263, SG 247.
* broker_name: Aon 434, Lockton Companies 432, Marsh McLennan 421, Howden Group 412, Gallagher 406, BMS Group 405.
* underwriter_name: 8 values, 283-338 policies each.
* cedant_name: 24 values; top 20 between 96 and 121 policies each (about 4% each).
* policy_status: Expired 1,758 (70.04%), Active 628 (25.02%), Cancelled 124 (4.94%). renewal_flag: true 1,514, false 996.
* Dates: inception 2022-12-13 .. 2026-12-10; expiry 2023-12-13 .. 2027-12-10; cancellation 2023-03-04 .. 2026-12-09.
* Amounts (min / max / avg USD): gwp 52,100.26 / 4,995,872.10 / 2,491,545.12; nwp 31,458.26 / 4,413,125.55 / 1,806,721.08; ceded_premium 8,997.52 / 2,207,177.53 / 684,824.03; earned_premium 0.00 / 4,995,825.73 / 2,108,678.62; brokerage_commission 7,104.49 / 1,232,945.64 / 447,217.35; other_uw_expenses 2,651.27 / 590,632.21 / 211,996.49. retention_ratio 0.5501 / 0.8999 / 0.72.

## Keys and joins
| column | references | orphan_rate | verified_cardinality |
|---|---|---|---|
| policy_id | referenced by claims, claim_valuations, exposures (many_to_one), renewals, submissions (one_to_one) | n/a (dimension side) | see data_model_summary.md |

Unreferenced policy keys: no claims 1,277 / 2,510 (50.88%); no exposures 515 (20.52%); no renewal record 1,145 (45.62%); every policy has exactly one bound submission (0 unreferenced).

## Coded values
* policy_status: Active 628, Expired 1,758, Cancelled 124. Meaning from column comment: status as of the as-of date (Active = before expiry). Cancelled rows all have cancellation_date; non-Cancelled rows none (0 mismatches either way).
* line_of_business: Marine / Aviation / Construction (comment-stated).
* currency (ISO 4217) and country_code (ISO 3166-1 alpha-2): comment-stated.
* writing_entity: 4 values (fictional group entities); meaning: carrier group entity that wrote the policy (comment-stated).

## Lineage
upstream_tables 0, downstream_tables 11, entity_types 3, last_seen 2026-12-12 12:26 UTC (system.access.table_lineage, 90 days; counts only).

## Usage
queries_30d 17, users_30d 2 (system.query.history). Usage sample has 17 distinct query shapes; no column appears in `JOIN ... ON` or `WHERE` in 2 or more shapes, so common join/filter columns: none found.

## Data quality flags
* 4 rows where nwp differs from gwp - ceded_premium, by at most 0.01 USD (rounding). Use nwp as stored.
* underwriting_year 2022 is a partial year (36 policies, inceptions from 2022-12-13 only).
* earned_premium min 0.00: policies incepting at the as-of date have not earned yet (earned_premium > gwp: 0 rows).
* retention_ratio is a row-level ratio: aggregate as sum(nwp)/sum(gwp), never avg.
* renewal_flag true on 1,514 policies but renewals has 1,365 rows keyed on the expiring policy; there is no column linking a renewing policy to its prior policy.

## Materialization signals
* `hot_table`: tied top-2 source table by queries_30d (17, with claims).
* `fan_out`: one side of many_to_one joins from claims, claim_valuations and exposures; premium measures double count if read through those joins.
