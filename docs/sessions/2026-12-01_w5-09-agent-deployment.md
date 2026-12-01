# Session 09 (wave 5): Genie Agent Deployment & Probe

Date: 2026-12-01. Build run `491547792738296`, branch `mg-genie-parameterize-synthetic-data` (verified read-only with `git rev-parse`), mode `edit` with `allow_execute` + `allow_deploy`. Continuation 0, first attempt. Skill loaded from workspace fallback (`mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md`); the UC skill id did not resolve.

## Work
1. **Render.** SDK wheel 0.1.2 installed from the `sdk_wheels` volume. Following session 08's note (the CLI render fails from the serverless shell), I ran `geniespace.main(['render','agents','.rendered','--params','../docs/registration/resolved_target.json','--check'], ws=WorkspaceClient())` from Python in `ontology-genie-agents/`. Result: rc 0, "target schema and 4 identifiers resolve". The rendered file has no `${` left.
2. **Validate / deploy** (approved: `bundle.deploy` of ontology-genie-agents, dev). `bundle validate --strict --target dev`: Validation OK. `bundle deploy --target dev`: created `genie_spaces.mkgs_insurance_agent` (deployment `1005726925603975`, version 1).
3. **Space id** from `bundle summary`: `01f1ed82fa39106e89b0b6ba3b66888c` (only genie_spaces resource). `GET /api/2.0/genie/spaces/<id>`: create/update time 2026-12-01T12:30:22Z, after the run start (11:26:13Z).
4. **Probe.** The first sample question was "What is the average claim severity by loss type?". It returned `COMPLETED` with a query attachment on `mv_mkgs_insurance_claims` that used `MEASURE(`Claim Severity`)`, and the query result was `SUCCEEDED`.
5. Results written to `docs/deployment/deployment_results.md`.

## Checks
| check | result |
|---|---|
| geniespace render --check | pass |
| bundle validate --strict --target dev (ontology-genie-agents) | pass |
| bundle deploy --target dev | pass |
| deployed after build run start | pass |
| agent_probe | pass (1/1 SUCCEEDED) |

## Notes / assumptions
* The render step writes `ontology-genie-agents/.rendered/mkgs_insurance_agent.geniespace.json`. This gitignored build output is outside `owned_paths`, but plan task 1 requires it, and session 08 produced the same output.
* Agent files and the overrides file were not edited. No Git commands were run.

## Requests
None.
