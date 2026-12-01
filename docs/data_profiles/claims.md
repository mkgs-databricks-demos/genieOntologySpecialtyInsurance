# Profile: hls_fde_dev.specialty_insurance.claims

* Rows: 3,201 | Size: 70,681 bytes | Files: 1 | Figures: exact
* Grain: one row per claim | Primary key: claim_id (verified by pattern C: 0 duplicate keys) | Role: fact
* Update cadence: static (synthetic load; 2 data commits, `CREATE OR REPLACE TABLE` + `WRITE`), last write 2026-12-01 (DESCRIBE HISTORY)
* Table comment: "Claims against specialty insurance policies. Includes paid, reserved, and IBNR amounts."
* No clustering or partition columns. No declared constraints.

## Columns
| column | type | null_rate | distinct | uniqueness_ratio | role (key, fk, measure, dimension, date, text) | comment |
|---|---|---|---|---|---|---|
| claim_id | string | 0.0 | 3,201 | 1.0 | key | Unique claim identifier |
| policy_id | string | 0.0 | 110 | 0.0344 | fk | Foreign key to policies |
| loss_date | date | 0.0 | 1,392 | 0.4349 | date | Date the loss event occurred |
| notification_date | date | 0.0 | 1,394 | 0.4355 | date | Date the claim was notified |
| claim_status | string | 0.0 | 4 | 0.0012 | dimension | Open, Closed, Reopened, Reserved |
| incurred_amount | decimal(15,2) | 0.0 | 3,201 | 1.0 | measure | Total incurred (paid + outstanding reserve) in USD per comment |
| paid_amount | decimal(15,2) | 0.0 | 3,201 | 1.0 | measure | Paid to date in USD |
| reserve_amount | decimal(15,2) | 0.0 | 1,893 | 0.5914 | measure | Outstanding case reserve in USD |
| ibnr_estimate | decimal(15,2) | 0.0 | 3,201 | 1.0 | measure | IBNR estimate in USD |
| loss_type | string | 0.0 | 15 | 0.0047 | dimension | Category of loss event |
| adjuster_name | string | 0.0 | 5 | 0.0016 | dimension | sensitive (values withheld); person names, withheld conservatively |
| severity | string | 0.0 | 4 | 0.0012 | dimension | Low, Medium, High, Catastrophic |

## Value distributions
* claim_status: Closed 1,309 (40.89%), Open 1,280 (39.99%), Reserved 502 (15.68%), Reopened 110 (3.44%)
* severity: Low 1,577 (49.27%), Medium 1,326 (41.42%), High 285 (8.90%), Catastrophic 13 (0.41%)
* loss_type (15 values, 197-238 rows each): Grounding 238, Hull Damage 234, Weather Damage 223, Piracy 215, Collision 215, Third Party Injury 214, Cargo Loss 213, Design Defect 213, Aircraft Damage 213, Environmental Spill 213, Passenger Liability 207, Third Party Liability 203, Property Damage 202, Delay 201, Ground Damage 197
* loss_date: 2022-01-03 .. 2026-10-11; notification_date: 2022-01-11 .. 2026-10-23
* Reporting lag (notification_date - loss_date): 0 .. 29 days, avg 14.5; never negative
* incurred_amount: 6,549.53 .. 4,129,019.27 (avg 1,141,465.24)
* paid_amount: 2,457.49 .. 4,129,019.27 (avg 738,637.99)
* reserve_amount: 0.00 .. 2,150,247.51 (avg 268,692.64)
* ibnr_estimate: 356.72 .. 779,076.35 (avg 143,712.96)

## Keys and joins
| column | references | orphan_rate | verified_cardinality |
|---|---|---|---|
| policy_id | hls_fde_dev.specialty_insurance.policies.policy_id | 0.0 | many_to_many (policies.policy_id is not unique; see data_model_summary.md) |

## Coded values
* claim_status: Closed 1,309, Open 1,280, Reserved 502, Reopened 110 (meaning: from column comment; every Closed claim has reserve_amount = 0, no other status does)
* severity: Low 1,577, Medium 1,326, High 285, Catastrophic 13 (meaning: from column comment)

## Lineage
upstream_tables 1, downstream_tables 0, entity_types 1, last_seen 2026-12-01 (90 days, counts only).

## Usage
queries_30d 1, users_30d 1. Common join/filter columns: skipped (usage sample not diverse: 1 distinct query shapes).

## Data quality flags
* `incurred_amount = paid_amount + reserve_amount` holds on only 1,309 of 3,201 rows (exactly the Closed claims). 1,525 rows are above and 367 below paid + reserve; it never equals paid + reserve + IBNR. Portfolio sum(incurred) / sum(paid + reserve) = 1.1332. Treat `incurred_amount` as the stated incurred figure; do not derive it from paid + reserve.
* Joining to `policies` fans out (3,201 claims become 956,820 rows) because of the policies duplicate grain.
* On the 179 uniquely keyed policies, all 272 linked claims have loss_date inside the policy period.

## Materialization signals
* `fan_out`: claims -> policies is many_to_many at present.
* `hot_table`: tie across all source tables (weak signal).
