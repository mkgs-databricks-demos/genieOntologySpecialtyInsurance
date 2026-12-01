# Inputs Report — genieOntologySpecialtyInsurance

Produced by build session `01` (wave `0`). Checks ran with the installed `genie_ontology_modeled_knowledge_sdk` wheel `0.1.2` (`config.load_config`, `validate_config`, `expand_tables`, `check_access`). Read-only on Unity Catalog.

## Config

| Field | Value |
|---|---|
| `target_catalog` | `hls_fde_dev` (exists) |
| `target_schema` | `specialty_insurance` |
| `domain_name` | `mkgs_insurance` |
| `domain_context` | Specialty insurance broking analytics across Marine, Aviation, and Construction (policy lifecycle, claims, renewals, exposures; loss ratio, GWP, NWP, combined ratio, reserve adequacy, ceded premium ratio, renewal retention) |
| `source_catalogs` | (none) |
| `source_schemas` | (none) |
| `source_tables` | 4 explicit tables (see below) |
| `warehouse_id` | `a9d5661ba5d1d6b5` |
| `max_metric_views_per_agent` | 30 |
| `sdk_distribution` | `wheel` |
| `pages_domain_id` | set (Discover domain for `mkgs_insurance`) |
| `skills` | `hls_fde_dev.dev_matthew_giglia_ontology_sdk`: `ontology_domain_research`, `ontology_context_extraction`, `ontology_deep_eda`, `ontology_mv_synthesis`, `ontology_agent_curation`, `ontology_tuning` |
| `validate_config` | 0 errors |

## Source tables

Expanded by `expand_tables` (4 tables, all `MANAGED`):

* `hls_fde_dev.specialty_insurance.claims` — 12 columns (3,201 rows)
* `hls_fde_dev.specialty_insurance.exposures` — 9 columns (3,285 rows)
* `hls_fde_dev.specialty_insurance.policies` — 18 columns (2,464 rows)
* `hls_fde_dev.specialty_insurance.renewals` — 11 columns (1,694 rows)

`check_access` returned no problems, and a `SELECT COUNT(*)` on each source table succeeded.

## Supplemental inputs

* `supplemental_volume_dirs`: none provided.
* `dashboard_inputs`: none provided.

## Access problems

none

## Date

2026-12-01
