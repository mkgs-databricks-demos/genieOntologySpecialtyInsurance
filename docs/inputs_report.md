# Inputs Report — mkgs_insurance

Produced by session 01 (wave 0) from `sdk_config.json` with the installed SDK wheel `genie_ontology_modeled_knowledge_sdk` 0.1.2 (`config.load_config`, `validate_config`, `expand_tables`, `check_access`). `validate_config` returned 0 errors.

## Config

| Field | Value |
|---|---|
| `target_catalog` | `hls_fde_dev` (exists) |
| `target_schema` | `specialty_insurance` |
| `domain_name` | `mkgs_insurance` |
| `domain_context` | Underwriting analytics for one specialty carrier's own book (Marine, Aviation, Construction), carrier underwriting-team perspective; submissions funnel, policy lifecycle, written/earned premium, expenses, outwards reinsurance, claims and quarterly development, renewals, exposures. Investment income and operating ratio out of scope. (Full text in `sdk_config.json`.) |
| `source_tables` | 6 explicit tables (listed below) |
| `source_catalogs` / `source_schemas` | none |
| `source_catalog_for_reads` / `source_schema_for_reads` | not set |
| `warehouse_id` | set (see `sdk_config.json`) |
| `max_metric_views_per_agent` | 30 |
| `sdk_distribution` | `wheel` |
| `pages_domain_id` | set (Discover domain present; wave 4 can publish) |
| `pages_status` | not set (default DRAFT) |
| `skills` | catalog `hls_fde_dev`, 6 ids: `ontology_domain_research`, `ontology_context_extraction`, `ontology_deep_eda`, `ontology_mv_synthesis`, `ontology_agent_curation`, `ontology_tuning` |
| `supplemental_volume_dirs` | none |
| `dashboard_inputs` | none |

## Source tables

Expanded by `expand_tables` (6 tables, all `MANAGED`; columns from Unity Catalog, rows from `SELECT COUNT(*)`):

* `hls_fde_dev.specialty_insurance.claim_valuations` — 13 columns, 22,274 rows
* `hls_fde_dev.specialty_insurance.claims` — 16 columns, 2,940 rows
* `hls_fde_dev.specialty_insurance.exposures` — 9 columns, 3,504 rows
* `hls_fde_dev.specialty_insurance.policies` — 23 columns, 2,510 rows
* `hls_fde_dev.specialty_insurance.renewals` — 11 columns, 1,365 rows
* `hls_fde_dev.specialty_insurance.submissions` — 11 columns, 8,750 rows

## Supplemental inputs

No supplemental inputs provided: `supplemental_volume_dirs` and `dashboard_inputs` are empty, so there was nothing to list.

## Access problems

none

## Date

2026-12-12
