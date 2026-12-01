# Profile: hls_fde_dev.specialty_insurance.policies

* Rows: 2,464 | Size: 107,883 bytes | Files: 8 | Figures: exact
* Grain: intended one row per policy, but **no unique key exists** (see Data quality flags) | Primary key: none verified (`policy_id` fails pattern C: 7 duplicated keys) | Role: dimension (policy) with additive premium measures
* Update cadence: static (synthetic load; 2 data commits, `CREATE OR REPLACE TABLE` + `WRITE`), last write 2026-12-01 (DESCRIBE HISTORY)
* Table comment: "Specialty insurance policies across Marine, Aviation, and Construction lines of business."
* No clustering or partition columns. No declared constraints in `information_schema.table_constraints`.

## Columns
| column | type | null_rate | distinct | uniqueness_ratio | role (key, fk, measure, dimension, date, text) | comment |
|---|---|---|---|---|---|---|
| policy_id | string | 0.0 | 186 | 0.0755 | key (not unique) | Unique policy identifier (comment); 10-char codes matching `^[A-Z]+-[0-9]+$` on every row |
| cedant_name | string | 0.0 | 24 | 0.0097 | dimension | Name of the insured entity (cedant); reference label (24 values, avg len 21.8) |
| facility_name | string | 0.0 | 359 | 0.1457 | text | sensitive (values withheld); avg len 33.6 |
| line_of_business | string | 0.0 | 3 | 0.0012 | dimension | Marine, Aviation, Construction |
| sub_line | string | 0.0 | 15 | 0.0061 | dimension | Sub-specialty within the line of business |
| inception_date | date | 0.0 | 1,201 | 0.4874 | date | Policy inception date |
| expiry_date | date | 0.0 | 1,201 | 0.4874 | date | Policy expiry date (always inception + 365 days) |
| gwp | decimal(15,2) | 0.0 | 2,464 | 1.0 | measure | Gross written premium in USD |
| nwp | decimal(15,2) | 0.0 | 2,464 | 1.0 | measure | Net written premium in USD |
| ceded_premium | decimal(15,2) | 0.0 | 2,464 | 1.0 | measure | Premium ceded to reinsurers in USD |
| retention_ratio | decimal(5,4) | 0.0 | 1,759 | 0.7139 | measure (ratio, non-additive) | NWP / GWP per row |
| currency | string | 0.0 | 4 | 0.0016 | dimension | Original currency code (amounts are stored in USD) |
| country_code | string | 0.0 | 6 | 0.0024 | dimension | Country of risk (ISO 3166-1 alpha-2) |
| broker_name | string | 0.0 | 6 | 0.0024 | dimension | Placing broker; reference label |
| underwriter_name | string | 0.0 | 8 | 0.0032 | dimension | sensitive (values withheld); person names, withheld conservatively |
| carrier_name | string | 0.0 | 12 | 0.0049 | dimension | Lead carrier; reference label |
| policy_status | string | 0.0 | 3 | 0.0012 | dimension | Active, Expired, Cancelled |
| renewal_flag | boolean | 0.0 | 2 | 0.0008 | dimension | True if the policy renews a prior policy |

## Value distributions
* line_of_business: Marine 837 (33.97%), Aviation 814 (33.04%), Construction 813 (33.00%)
* sub_line: Marine Liability 195, Airport Liability 183, Environmental 183, Hull 179, Surety 171, General Aviation 166, P&I 160, Aerospace Products 159, Professional Indemnity 159, Offshore Energy 158, Space 157, CAR/EAR 153, Airlines 149, Delay in Start-Up 147, Cargo 145
* currency: USD 1,021 (41.44%), GBP 993 (40.30%), EUR 418 (16.96%), JPY 32 (1.30%)
* country_code: US 843, GB 730, DE 575, JP 219, SG 85, NO 12
* broker_name: Lockton Companies 430, Marsh McLennan 423, Howden Group 414, BMS Group 406, Gallagher Re 402, Aon Reinsurance 389
* carrier_name: 12 values, 179-227 rows each (Beazley Group 227 highest, Allianz Global Corporate 179 lowest)
* cedant_name (top 20 of 24 shown in the query; 96-133 rows each): Mediterranean Cargo Corp 133 highest
* policy_status: Active 1,728 (70.13%), Expired 659 (26.75%), Cancelled 77 (3.13%)
* renewal_flag: true 1,446 (58.69%), false 1,018 (41.31%)
* inception_date: 2022-01-01 .. 2025-12-30; expiry_date: 2023-01-01 .. 2026-12-30
* gwp: 53,946.70 .. 4,996,837.38 (avg 2,507,333.14)
* nwp: 34,624.29 .. 4,467,937.01 (avg 1,812,280.23)
* ceded_premium: 6,500.58 .. 2,198,314.08 (avg 695,052.91)
* retention_ratio: 0.5503 .. 0.9000 (avg 0.7232)

## Keys and joins
| column | references | orphan_rate | verified_cardinality |
|---|---|---|---|
| policy_id | referenced by claims.policy_id (76 of 186 keys unreferenced, 0.4086) | n/a | many_to_many (claims -> policies) |
| policy_id | referenced by exposures.policy_id (34 of 186 unreferenced, 0.1828) | n/a | many_to_many (exposures -> policies) |
| policy_id | referenced by renewals.policy_id (53 of 186 unreferenced, 0.2849) | n/a | many_to_many (renewals -> policies) |

## Coded values
* line_of_business: Marine, Aviation, Construction (meaning: from column comment)
* policy_status: Active, Expired, Cancelled (meaning: from column comment)
* currency: USD, GBP, EUR, JPY (ISO 4217 per comment)
* country_code: US, GB, DE, JP, SG, NO (ISO 3166-1 alpha-2 per comment)
* renewal_flag: true / false (meaning: from column comment)

## Lineage
upstream_tables 0, downstream_tables 3, entity_types 1, last_seen 2026-12-01 (90 days, counts only).

## Usage
queries_30d 1, users_30d 1. Common join/filter columns: skipped (usage sample not diverse: 1 distinct query shapes).

## Data quality flags
* **Duplicate grain (critical):** 179 `policy_id` values have exactly 1 row; 7 values have 305, 310, 315, 330, 330, 342 and 353 rows (2,285 rows, 93% of the table). `policy_id + inception_date + facility_name` still has 1 duplicate group; no column combination tested is unique. One `policy_id` spans 2 lines of business. Likely a synthetic data generation defect, since on the 179 uniquely keyed policies every linked claim's `loss_date` falls inside the policy period and every linked renewal has `renewal_date = expiry_date` and `prior_gwp = gwp`.
* Arithmetic is consistent: `gwp = nwp + ceded_premium` and `retention_ratio = nwp / gwp` on every row (0 exceptions).
* `retention_ratio` is a per-row ratio: recompute as sum(nwp) / sum(gwp), never average.
* `currency` holds the original currency while amounts are USD: do not use it to convert.

## Materialization signals
* `fan_out`: every join into `policies` is many_to_many at present.
* `hot_table`: usage ties at 1 query across all 4 source tables, so all are included at the cut-off (weak signal).
