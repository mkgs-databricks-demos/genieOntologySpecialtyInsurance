# 2026-12-12 — Wave 0 / Session 01: Inputs Check & Report

Run `365602893036369`, branch `mg-genie-build-2`, mode `edit` (allow_execute).

## Problems / root causes

None. All inputs valid and readable.

## Work done

1. Branch check (read-only, Repos API): Git folder on `mg-genie-build-2` @ `981bf3b`, not `main`.
2. Installed SDK wheel 0.1.2 from the SDK `sdk_wheels` volume on serverless; `load_config` + `validate_config` on `sdk_config.json`: 0 errors.
3. `expand_tables(cfg, WorkspaceClient())`: 6 tables (claim_valuations, claims, exposures, policies, renewals, submissions). `check_access`: no problems.
4. Independent check: `ws.catalogs.get('hls_fde_dev')` OK; `ws.tables.get` + `SELECT COUNT(*)` succeeded on all 6 (rows: 22,274 / 2,940 / 3,504 / 2,510 / 1,365 / 8,750).
5. No supplemental volume dirs or dashboard inputs configured.
6. Wrote `docs/inputs_report.md` (Config, Source tables, Supplemental inputs, Access problems = none, Date).

## Decisions

* `sdk_config.json` not edited (input only). Warehouse id and domain id described as "set" in the report rather than copied, to keep workspace identifiers out of committed docs.

## Files modified

* `docs/inputs_report.md` (new)

## Checks

| Check | Result |
|---|---|
| branch check | pass |
| validate_config 0 errors | pass |
| expand_tables | pass (6 tables) |
| check_access | pass (none) |
| inputs_report lists every expanded table, Access problems = none | pass |

## Requests

None. Note for wave 1: 6 source tables now (submissions and claim_valuations are new vs build 1); session 04 needs a profile for each.
