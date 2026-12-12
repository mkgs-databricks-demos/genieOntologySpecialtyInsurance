# Genie Agent Deployment Results

* Build run: 1030846869071299 (wave 5, session 09) | Branch: mg-genie-build-2 @ 71f313a
* Bundle: `ontology-genie-agents`, target `dev`, engine `direct`, deployment 3199433793578717 version 1
* Render: `geniespace render ontology-genie-agents/agents ontology-genie-agents/.rendered --params docs/registration/resolved_target.json --check` -> "check: target schema and 6 identifiers resolve", 1 file rendered, no `${` tokens left
* `bundle validate --strict --target dev`: Validation OK!
* `bundle deploy --target dev`: "Created genie_spaces.mkgs_insurance_agent" (1 created, 0 changed, 0 deleted)

## Agents

| Resource key | Title | Space id | Deploy time (UTC) | Probe question | Attachment type | Query state | Error |
|---|---|---|---|---|---|---|---|
| `mkgs_insurance_agent` | [dev matthew_giglia] Specialty Insurance Agent | `01f1f6381e961c2486835bb8b1d9bda5` | 2026-12-12T14:27:11.699Z (space `create_time` = `update_time`) | What is the incurred age-to-age factor by accident year and development months? | query (+ text summary) | SUCCEEDED (56 rows) | none |

## Probe detail

* Probe question = first entry of `config.sample_questions` in `agents/mkgs_insurance_agent.geniespace.json`.
* Conversation `01f1f638295212ba9b37d6a137c93f86`, message `01f1f638296818e396e8726ed7730c7a`, status COMPLETED in about 18 s.
* Genie SQL: `SELECT `Accident Year`, `Development Months`, MEASURE(`Incurred Age-to-Age Factor`) ... FROM hls_fde_dev.dev_matthew_giglia_specialty_insurance.mv_mkgs_insurance_claim_development ... GROUP BY ALL` (the expected view and measure).
* Space warehouse: the project warehouse from `resolved_target.json`; data sources = the 6 `mv_mkgs_insurance_*` metric views.

## agent_probe

**pass**: 1 of 1 agents answered its first sample question with a SUCCEEDED query attachment.
