# Profile: hls_fde_dev.specialty_insurance.exposures

* Rows: 3,285 | Size: 42,300 bytes | Files: 1 | Figures: exact
* Grain: one row per insured asset exposure | Primary key: exposure_id (verified by pattern C: 0 duplicate keys) | Role: fact
* Update cadence: static (synthetic load; 2 data commits, `CREATE OR REPLACE TABLE` + `WRITE`), last write 2026-12-01 (DESCRIBE HISTORY)
* Table comment: "Exposure details for insured assets across specialty lines. Includes vessels, aircraft, and construction projects."
* No clustering or partition columns. No declared constraints.

## Columns
| column | type | null_rate | distinct | uniqueness_ratio | role (key, fk, measure, dimension, date, text) | comment |
|---|---|---|---|---|---|---|
| exposure_id | string | 0.0 | 3,285 | 1.0 | key | Unique exposure identifier |
| policy_id | string | 0.0 | 152 | 0.0463 | fk | Foreign key to policies |
| asset_name | string | 0.0 | 480 | 0.1461 | text | sensitive (values withheld); avg len 29.2 |
| asset_type | string | 0.0 | 20 | 0.0061 | dimension | Type of asset |
| sum_insured | decimal(15,2) | 0.0 | 3,285 | 1.0 | measure | Total sum insured in USD |
| deductible | decimal(15,2) | 0.0 | 3,284 | 0.9997 | measure | Deductible in USD |
| territory | string | 0.0 | 17 | 0.0052 | dimension | Primary operating territory or region |
| risk_score | decimal(3,1) | 0.0 | 91 | 0.0277 | measure (score, non-additive) | Internal risk score (1.0 low .. 10.0 high) |
| classification | string | 0.0 | 5 | 0.0015 | dimension | Classification society or rating |

## Value distributions
* asset_type (20 values, 148-182 rows each): Bridge 182, Business Jet 179, Tunnel 178, Ro-Ro Vessel 177, Bulk Carrier 177, Container Ship 176, Helicopter 167, Commercial Aircraft 165, Rail Infrastructure 164, High-Rise 162, Fishing Vessel 161, Yacht 160, Power Plant 160, Tanker 159, Offshore Platform 157, Data Center 156, Airport 155, Cargo Aircraft 154, LNG Carrier 148, Satellite 148
* territory (17 values): North America 335, Europe 333, Global 313, Southeast Asia 182, Baltic Sea 177, North Atlantic 177, Asia-Pacific 176, Offshore 167, UK 164, London 162, South Pacific 161, Middle East 160, Mediterranean 160, Middle East Gulf 159, North Sea 157, Trans-Atlantic 154, LEO 148
* classification: DNV 1,258 (38.30%), Bureau Veritas 855 (26.03%), Lloyds Register 822 (25.02%), ABS 288 (8.77%), ClassNK 62 (1.89%)
* sum_insured: 202,972.72 .. 112,328,272.16 (avg 31,695,296.01)
* deductible: 583.38 .. 291,983.90 (avg 85,929.92)
* risk_score: 1.0 .. 10.0 (avg 5.471)

## Keys and joins
| column | references | orphan_rate | verified_cardinality |
|---|---|---|---|
| policy_id | hls_fde_dev.specialty_insurance.policies.policy_id | 0.0 | many_to_many (policies.policy_id is not unique; see data_model_summary.md) |

## Coded values
* classification: DNV 1,258, Bureau Veritas 855, Lloyds Register 822, ABS 288, ClassNK 62 (meaning: classification society per column comment)

## Lineage
upstream_tables 1, downstream_tables 0, entity_types 1, last_seen 2026-12-01 (90 days, counts only).

## Usage
queries_30d 1, users_30d 1. Common join/filter columns: skipped (usage sample not diverse: 1 distinct query shapes).

## Data quality flags
* Joining to `policies` fans out (3,285 exposures become 984,675 rows) because of the policies duplicate grain.
* `territory` mixes granularities (regions, seas, a city, `Global`, `LEO` orbit); fine as a label, not a geography hierarchy.
* `risk_score` is a score: average it, never sum.

## Materialization signals
* `fan_out`: exposures -> policies is many_to_many at present.
* `hot_table`: tie across all source tables (weak signal).
