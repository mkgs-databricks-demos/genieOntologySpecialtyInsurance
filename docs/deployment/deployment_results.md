# Genie Agent Deployment Results

Build run `491547792738296` (started 2026-12-01T11:26:13Z), wave 5, session 09. Bundle `ontology-genie-agents`, target `dev`, branch `mg-genie-parameterize-synthetic-data` (commit `8891e68`). Rendered from `docs/registration/resolved_target.json` (`hls_fde_dev.dev_matthew_giglia_specialty_insurance`, warehouse `a9d5661ba5d1d6b5`).

## Agents

| resource key | space id | title | deploy time (UTC) | probe question | attachment type | query state | error |
|---|---|---|---|---|---|---|---|
| `mkgs_insurance_agent` | `01f1ed82fa39106e89b0b6ba3b66888c` | [dev matthew_giglia] Specialty Insurance Agent | 2026-12-01T12:30:22Z (space `create_time` = `update_time`) | What is the average claim severity by loss type? | query | SUCCEEDED | none |

Deploy: `bundle deploy --target dev` -> `Created genie_spaces.mkgs_insurance_agent` (1 created, 0 changed, 0 deleted), deployment `1005726925603975` version 1. The deploy time is after the build run start.

## Probe detail

* Probe question: the first entry of `config.sample_questions` in the deployed space.
* Conversation `01f1ed83060a194e9947004c944a8a69`, message `01f1ed83062016cabd5d2f481e0f39ea`, status `COMPLETED`.
* Query attachment `01f1ed830a5f1ce1b94da3159c040c9f`: `SELECT `Loss Type`, MEASURE(`Claim Severity`) ... FROM hls_fde_dev.dev_matthew_giglia_specialty_insurance.mv_mkgs_insurance_claims GROUP BY ALL ORDER BY `Claim Severity` DESC`. `get_message_attachment_query_result` state `SUCCEEDED`. The first row returned was Delay, about 1.28M USD.
* Genie also returned a text summary attachment that matched the query result.

## agent_probe

| agent | result |
|---|---|
| `mkgs_insurance_agent` | pass (SUCCEEDED query attachment) |
