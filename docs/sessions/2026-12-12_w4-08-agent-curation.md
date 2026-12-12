# Session 08 (wave 4): Genie Agent Curation

* Run: 1030846869071299 | Branch: mg-genie-build-2 (checked read-only with `git rev-parse`) | Mode: edit | Date: 2026-12-12
* Session-runner UC skill id did not load through readSkillFile; used the workspace fallback `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md`.
* Curation skill: UC id `hls_fde_dev.dev_matthew_giglia_ontology_sdk.ontology_agent_curation` did not load (same as earlier sessions); used the fallback `skills/ontology-agent-curation/SKILL.md` from the SDK checkout.
* SDK: wheel 0.1.2 installed into the session from `<sdk_volume_path>/releases/0.1.2/`.

## What was done
1. Built the metric view list from `ontology-metric-views/metric_views/manifest.json` (6 entries; all 6 are registered per `docs/registration/registration_results.md`) with `geniespace.mv_refs_from_manifest`, then `plan_agents(mvs, max_per_agent=30)`. `effective_max_per_agent(30)` = 30, so the result is **one agent**: `mkgs_insurance_agent`, with 6 views and no related agents.
2. `build_space` -> `ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json`, written with the workspace import API (`RAW`, overwrite). The read-back sha256 matches the `space_to_json` text. `validate_space` returns no errors.
3. `resources/genie_agents.yml`: replaced the template `ontology_agent` placeholder with `mkgs_insurance_agent` (title "Specialty Insurance Agent", same warehouse, parent path and permissions, `file_path: ../.rendered/mkgs_insurance_agent.geniespace.json`). There was no old placeholder agent file in `agents/` (only `.gitkeep`), so nothing needs deleting.
4. `write_domain_manifest(plans, 'docs/domain_manifest.yml', descriptions=...)`: domain `mkgs_insurance` with subdomains claims (claim_development, claims), renewals (renewals) and underwriting (exposure, premium, submissions), all pointing at `mkgs_insurance_agent`. **This is a proposal only**: no UC domains or subdomains were created.
5. Rendered to `.rendered/` (gitignored) from `docs/registration/resolved_target.json`, then ran `bundle validate --strict --target dev`.

## Agent content
* **Data sources (6, tokenized):** `${target_catalog}.${target_schema}.mv_mkgs_insurance_{claim_development,claims,exposure,premium,renewals,submissions}`.
* **Sample questions (8):** each maps to a KPI in the session 05 KPI -> metric view table:
  * GWP and NWP by line and underwriting year (premium)
  * combined ratio by writing entity (premium)
  * gross and net loss ratio by underwriting year (premium)
  * hit ratio by broker (submissions)
  * outstanding claims and total reserves by line (claims)
  * incurred age-to-age factor by accident year and development months (claim_development)
  * renewal retention and RARC by line (renewals)
  * total sum insured by territory and asset type (exposure)
* **Text instructions (1):** compare measures from different metric views by aggregating each view separately with `MEASURE()` in its own CTE, grouped by a shared dimension (Policy ID, Broker, Line of Business, Writing Entity or Underwriting Year), then joining the CTE results. Reason: a metric view cannot express how to combine itself with another view. In build 1, most tuning failures were cross-view questions, and the build-1 G1 fix removed an instruction that forbade combining views. This line does not restate any measure comment or synonym.
* **Example SQL (2, multi-step only, `MEASURE()` with backticked YAML names):**
  * top 5 brokers by GWP with hit ratio (cross-view premium + submissions)
  * GWP year-over-year change by line of business (period over period with `LAG`)
  * After rendering, both pass `EXPLAIN` (no planning error) and run: the first returns 5 rows, the second 15.
* **Join specs: none.** The `verified_cardinality` rows in `data_model_summary.md` are between source tables, and those joins are already inside the metric view YAML. Metric views cannot be joined directly at the metric view grain, so cross-view questions use the CTE pattern above.

## Checks
| Check | Result |
|---|---|
| `validate_space` (built doc and read-back file) | pass, no errors |
| Read-back sha256 equals `space_to_json` text | pass |
| No literal catalog, schema or warehouse id in the committed agent file | pass (searched the text for the resolved catalog, schema and warehouse id: none found) |
| Views per agent <= 30, all registered | pass (6 of 6 registered) |
| `check_identifiers` on target schema + 6 identifiers | pass, no problems |
| Render (`render_dir` with `resolved_target.json`) | pass, 1 file, no unresolved `${` tokens |
| `EXPLAIN` + run of rendered example SQL | pass (2/2) |
| `bundle validate --strict --target dev` (ontology-genie-agents) | pass, "Validation OK!" |
| `docs/domain_manifest.yml` exists | pass |

## Findings / notes
* The render CLI (`python -m genie_ontology_modeled_knowledge_sdk.geniespace render ... --check`) exited 1 in a serverless subprocess with `default auth: runtime: 'NoneType' object has no attribute 'parent_header'`. This is an auth problem with notebook-runtime credentials inside a child process, not an agent file problem. I ran the same steps in-process instead (`check_identifiers` with the target schema, then `render_dir`), and both passed. Possible SDK improvement: document the in-process path, or have the CLI fall back when runtime auth is unavailable.
* `geniespace.config_warnings` does not exist in SDK 0.1.2, although the curation skill mentions it. No warning applies anyway: `max_metric_views_per_agent` is 30.
* Downstream: session 09 deploys resource key `mkgs_insurance_agent` (`file_path ../.rendered/mkgs_insurance_agent.geniespace.json`). A build-2 deploy creates a new Genie space id.

## Files modified
* `ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json` (new)
* `ontology-genie-agents/resources/genie_agents.yml` (placeholder replaced)
* `docs/domain_manifest.yml` (new)
* `ontology-genie-agents/.rendered/mkgs_insurance_agent.geniespace.json` (render output for validate; gitignored, not committed)

## Requests
none
