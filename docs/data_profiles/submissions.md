# Profile: hls_fde_dev.specialty_insurance.submissions

* Rows: 8,750 | Size: 70,198 bytes | Files: 1 | Figures: exact
* Grain: one row per broker submission | Primary key: `submission_id` (verified by pattern C, 0 duplicate keys) | Role: fact (submission funnel)
* Update cadence: static batch; last data write 2026-12-12 12:24 UTC; 2 data commits (CREATE OR REPLACE TABLE, WRITE), first 2026-12-12 12:24 UTC (new table in build 2). No clustering columns.

## Columns
| column | type | null_rate | distinct | uniqueness_ratio | role | comment |
|---|---|---|---|---|---|---|
| submission_id | string | 0.0 | 8750 | 1.0 | key | Unique submission identifier |
| policy_id | string | 0.7131 | 2510 | 0.2869 | fk | Policy written from this submission; set only when Bound |
| received_date | date | 0.0 | 1501 | 0.1715 | date | Date received by underwriting |
| submission_type | string | 0.0 | 2 | 0.0002 | dimension | New / Renewal |
| submission_status | string | 0.0 | 5 | 0.0006 | dimension | Received, Quoted, Bound, Declined, Not Taken Up |
| cedant_name | string | 0.0 | 24 | 0.0027 | dimension | Insured; reference label (24 values, avg len 21.7) |
| line_of_business | string | 0.0 | 3 | 0.0003 | dimension | Line |
| sub_line | string | 0.0 | 15 | 0.0017 | dimension | Class |
| broker_name | string | 0.0 | 6 | 0.0007 | dimension | Submitting broker; reference label |
| underwriter_name | string | 0.0 | 8 | 0.0009 | dimension | Handling underwriter; reference label |
| quoted_gwp | decimal(15,2) | 0.3178 | 5969 | 0.6822 | measure | Quoted gross premium; NULL when no quote issued |

## Value distributions
* submission_type: New 4,797 (54.82%), Renewal 3,953 (45.18%).
* submission_status: Not Taken Up 3,365 (38.46%), Declined 2,684 (30.67%), Bound 2,510 (28.69%), Received 97 (1.11%), Quoted 94 (1.07%).
* line_of_business: Marine 4,387, Construction 2,263, Aviation 2,100. sub_line: same 15 classes as policies (Offshore Energy 950 highest, Airlines 379 lowest).
* broker_name: Lockton Companies 1,519, Aon 1,504, Marsh McLennan 1,457, Howden Group 1,445, Gallagher 1,421, BMS Group 1,404.
* underwriter_name: 8 values, 978-1,179 each. cedant_name: 24 values, top 20 between 354 and 395 each.
* received_date 2022-10-06 .. 2026-12-10. quoted_gwp min 52,083.00 / max 5,356,332.67 / avg 2,508,615.23.

## Keys and joins
| column | references | orphan_rate | verified_cardinality |
|---|---|---|---|
| policy_id | policies.policy_id | 0.0 (of 2,510 non-null keys) | one_to_one (non-null keys only) |

## Coded values
* submission_status: Received (pending), Quoted (pending), Bound, Declined, Not Taken Up (comment-stated). Bound rows always have policy_id and non-Bound rows never do (0 mismatches). Received and Declined rows never have quoted_gwp (0 rows).
* submission_type: New / Renewal; agrees with policies.renewal_flag for every bound submission (0 mismatches).

## Lineage
upstream_tables 1, downstream_tables 0, entity_types 1, last_seen 2026-12-12 12:25 UTC (counts only).

## Usage
queries_30d 0, users_30d 0 (new table). Common join/filter columns: skipped (usage sample not diverse: 0 distinct query shapes).

## Data quality flags
* policy_id null for 71.31% of rows by design (unbound submissions); not orphans. Count submissions from this table, not through policies.
* quoted_gwp null for 31.78% (no quote issued): quote ratio = count(quoted_gwp IS NOT NULL) / count(*).

## Materialization signals
none (8,750 rows, no usage in the last 30 days, one_to_one join only).
