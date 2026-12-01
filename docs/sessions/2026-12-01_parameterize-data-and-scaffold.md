# 2026-12-01 — Parameterize synthetic data notebook and scaffold the SDK project

Branch: `mg-genie-parameterize-synthetic-data`

## Summary

* Parameterized `notebooks/generate_synthetic_data` and loaded the four source tables into `hls_fde_dev.specialty_insurance`.
* Scaffolded the project with the Genie Ontology Modeled Knowledge SDK init notebook (SDK 0.1.2), with domain `mkgs_insurance`.

## Problems and root causes

| Problem | Root cause | Fix |
| --- | --- | --- |
| Claims and exposures inserts failed with `INVALID_NON_DETERMINISTIC_EXPRESSIONS` | `rand()` used in `JOIN ... ON` conditions | Moved sampling into `WHERE` (claims: `rand() < 0.35 * 0.25`; exposures: single join on a unioned asset list, `rand() < 0.2`) |
| Table tags failed with `UC_TAG_POLICY_VALUE_NOT_ALLOWED` | `domain` is a governed tag allowing only finance, sales, supply_chain, quality, hr, operations | Replaced with governed tag `mkgs_insurance` = `<line>_<table>` |
| Could not create governed tag `mkgs_specialty_insurance` | Account reached its governed tag limit | Deleted unused `mkgs_email_address` (one ungoverned leftover on `mkgs_dev.dev_matthew_giglia_redpanda.profiles.email`) and created `mkgs_insurance` |
| First init run rendered the run kit with domain `specialty_insurance` | `domain_name` taken from `sdk_config.json`; this metastore uses `mkgs_insurance` | Set `domain_name = mkgs_insurance`, reran init with `force = true` |
| `force` rerun dropped `pages_domain_id` and the `skills` block from `sdk_config.json` | Scaffold rewrites `sdk_config.json` from widget values only | Re-added both by hand; validated against the SDK config schema (0 errors) |
| Init prerequisite check reports "not inside a Git folder" | SDK `setup_project._git_folder` only accepts workspace object type `REPO`; this CLI-enabled Git folder reports `DIRECTORY` | Not fixed (SDK bug); the folder is a Git folder on a feature branch |

## Changes

* **Notebook parameters:** `catalog_use`, `schema_use`, `domain_tag_key` (default `mkgs_insurance`), `domain_tag_line` (default `specialty`).
* **Variable cell:** `DECLARE OR REPLACE VARIABLE` + `SET VAR` for `catalog_name`, `schema_name`, `domain_tag_key`, `domain_tag_line`, with `assert_true` validation of the tag inputs.
* **Table references:** `IDENTIFIER(catalog_name || '.' || schema_name || '.<table>')` everywhere.
* **Tags cell:** `EXECUTE IMMEDIATE` (SET TAGS needs literals), table name passed as `IDENTIFIER(:tbl)`; verification query uses `session.` qualified variables.
* **Data loaded:** policies 2,464, claims 3,201, renewals 1,694, exposures 3,285; no orphan foreign keys.
* **Scaffold:** both bundles (`ontology-metric-views`, `ontology-genie-agents`), run kit in `docs/plans/` (13 plans + `waves.json`), docs folders, `PROJECT_MEMORY.md`. Gitignored `variable-overrides.json` written for the `dev` target of both bundles.

## Decisions

* Domain name for this metastore: `mkgs_insurance` (Discover domain `a85c5b1d-d636-496f-86f4-df97cb929cf8`).
* Governed tag `mkgs_insurance` values follow `<line>_<table>` so other insurance lines can reuse it.
* Warehouse: reuse `demo-warehouse` (`a9d5661ba5d1d6b5`).
* Init notebook run as a one-time job run (`runs/submit`) with widget values as parameters, so the SDK checkout is not edited. Runs: `413171768030319`, `845470510537226` (force).
* SDK inputs: wheel `releases/0.1.2` in `/Volumes/hls_fde_dev/dev_matthew_giglia_ontology_sdk/sdk_wheels`; skills in `hls_fde_dev.dev_matthew_giglia_ontology_sdk`.
* Dev metric view schema: `hls_fde_dev.dev_matthew_giglia_specialty_insurance`.

## Open items

* `prd` target would register metric views in the source schema (`specialty_insurance`); decide before a `prd` deploy.
* Fix the SDK Git folder check.
* README Step 2 still describes find-and-replace instead of notebook parameters.

## Files modified

* `notebooks/generate_synthetic_data.py`
* `sdk_config.json`
* `README.md`
* `PROJECT_MEMORY.md`, `docs/**`, `ontology-metric-views/**`, `ontology-genie-agents/**` (scaffold)
