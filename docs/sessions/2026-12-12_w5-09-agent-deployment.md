# Session 09 (wave 5): Genie Agent Deployment & Probe

* Run: 1030846869071299 | Branch: mg-genie-build-2 (checked read-only with `git rev-parse`; HEAD 71f313a, clean) | Mode: edit (allow_execute, allow_deploy) | Date: 2026-12-12
* Session-runner UC skill id did not load through readSkillFile; used the workspace fallback `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md`.
* SDK: wheel 0.1.2 installed into the session from `<sdk_volume_path>/releases/0.1.2/`.
* Approval used: `bundle.deploy` of `ontology-genie-agents` (`dev`), from the prompt's owner authorizations. Nothing else side-effecting was run.

## What was done
1. Prerequisites: `ontology-genie-agents/.databricks/bundle/dev/variable-overrides.json` exists (not read or printed). `docs/registration/resolved_target.json` present.
2. Render: the CLI `python -m genie_ontology_modeled_knowledge_sdk.geniespace render ... --check` exited 1 in a serverless subprocess with `default auth: runtime: 'NoneType' object has no attribute 'parent_header'` (same as session 08: notebook-runtime credentials are not available to a child process). Ran the same CLI entry point in-process instead, `geniespace.main([...same args incl. --check...], ws=WorkspaceClient())` (the `ws` injection the CLI exposes): rc 0, "check: target schema and 6 identifiers resolve", rendered `.rendered/mkgs_insurance_agent.geniespace.json` (gitignored), no `${` tokens left.
3. `bundle validate --strict --target dev`: Validation OK!
4. `bundle deploy --target dev` (started 14:27:09Z): Created `genie_spaces.mkgs_insurance_agent`; 1 created, 0 changed, 0 deleted. Deployment 3199433793578717 v1.
5. `bundle summary`: space id `01f1f6381e961c2486835bb8b1d9bda5`, title "[dev matthew_giglia] Specialty Insurance Agent". `GET /api/2.0/genie/spaces/<id>`: create/update_time 2026-12-12T14:27:11.699Z, after the build run started.
6. Probe: first sample question "What is the incurred age-to-age factor by accident year and development months?" -> COMPLETED in ~18 s, query attachment on `mv_mkgs_insurance_claim_development` with `MEASURE(`Incurred Age-to-Age Factor`)`, query result SUCCEEDED, 56 rows, plus a text summary.
7. Wrote `docs/deployment/deployment_results.md`.

## Checks
| Check | Result |
|---|---|
| render --check (in-process CLI main) | pass |
| `bundle validate --strict --target dev` | pass |
| `bundle deploy --target dev` | pass |
| space deployed after run start | pass (14:27:11Z) |
| agent_probe | pass (1/1 SUCCEEDED query attachment) |

## Notes
* A new Genie space id was created for build 2 (build 1's space was destroyed before this build), as expected.
* SDK improvement (repeat of session 08's finding): the render CLI cannot authenticate in a serverless subprocess; document `geniespace.main(argv, ws=WorkspaceClient())` as the in-process path, or fall back when runtime auth is unavailable.
* The `.rendered/` file is a render output required by plan task 1 (gitignored, not committed); it is outside `owned_paths` and is not listed in `files_changed`.

## Files modified / assets
* `docs/deployment/deployment_results.md` (new)
* Asset: Genie space `01f1f6381e961c2486835bb8b1d9bda5` (bundle `ontology-genie-agents`, dev, key `mkgs_insurance_agent`)

## Requests
none
