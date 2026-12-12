# Profile: hls_fde_dev.specialty_insurance.exposures

* Rows: 3,504 | Size: 53,262 bytes | Files: 1 | Figures: exact
* Grain: one row per insured asset on a policy | Primary key: `exposure_id` (verified by pattern C, 0 duplicate keys) | Role: fact
* Update cadence: static batch; last data write 2026-12-12 12:25 UTC; 6 data commits since 2026-12-01. No clustering columns.

## Columns
| column | type | null_rate | distinct | uniqueness_ratio | role | comment |
|---|---|---|---|---|---|---|
| exposure_id | string | 0.0 | 3504 | 1.0 | key | Unique exposure identifier |
| policy_id | string | 0.0 | 1995 | 0.5693 | fk | FK to policies |
| asset_name | string | 0.0 | 168 | 0.0479 | dimension | Insured asset name; sensitive (values withheld): `name` token, 168 distinct, avg len 29.2 |
| asset_type | string | 0.0 | 20 | 0.0057 | dimension | Type of asset |
| sum_insured | decimal(15,2) | 0.0 | 3504 | 1.0 | measure | Total sum insured USD |
| deductible | decimal(15,2) | 0.0 | 3504 | 1.0 | measure | Deductible USD |
| territory | string | 0.0 | 17 | 0.0049 | dimension | Operating territory |
| risk_score | decimal(3,1) | 0.0 | 91 | 0.026 | measure (score, average) | 1.0 low .. 10.0 high |
| classification | string | 0.0 | 5 | 0.0014 | dimension | Classification society |

## Value distributions
* asset_type (20): Offshore Platform 261, Container Ship 259, Bulk Carrier 257, Tanker 249, Fishing Vessel 243, Ro-Ro Vessel 243, Yacht 242, LNG Carrier 239, Bridge 138, High-Rise 135, Data Center 134, Power Plant 133, Satellite 129, Helicopter 129, Rail Infrastructure 127, Business Jet 125, Tunnel 125, Cargo Aircraft 115, Airport 112, Commercial Aircraft 109.
* territory (17): Global 348, North Sea 261, Asia-Pacific 259, North America 259, North Atlantic 257, Middle East Gulf 249, Baltic Sea 243, South Pacific 243, Mediterranean 242, Europe 237, Southeast Asia 138, London 135, Middle East 133, LEO 129, Offshore 129, UK 127, Trans-Atlantic 115.
* classification: DNV 859, Lloyds Register 844, Bureau Veritas 678, ClassNK 571, ABS 552.
* min / max / avg: sum_insured 255,968.56 / 113,274,402.45 / 32,832,232.62; deductible 584.74 / 296,649.33 / 88,399.75; risk_score 1.0 / 10.0 / 5.55.

## Keys and joins
| column | references | orphan_rate | verified_cardinality |
|---|---|---|---|
| policy_id | policies.policy_id | 0.0 | many_to_one (max 5 exposures per policy) |

## Coded values
* classification: DNV, Lloyds Register, Bureau Veritas, ClassNK, ABS (classification society or rating, comment-stated). Applied to all asset types, including non-marine assets (meaning for aviation/construction: not confirmed).

## Lineage
upstream_tables 1, downstream_tables 1, entity_types 2, last_seen 2026-12-12 12:25 UTC (counts only).

## Usage
queries_30d 13, users_30d 2. Usage sample has 13 distinct query shapes; no column appears in `JOIN ... ON` or `WHERE` in 2 or more shapes.

## Data quality flags
* 515 of 2,510 policies (20.52%) have no exposure rows: a count of policies through exposures is lower than the policy count.
* No exposure date column: exposures are a static as-of snapshot; time slicing must come from the policy (underwriting_year, inception_date).
* risk_score is a score: average it, never sum.

## Materialization signals
* `fan_out`: many_to_one to policies (premium repeats per exposure row if joined).
