# Session 08 (wave 4): Genie Agent Curation

Date: 2026-12-01. Build run `491547792738296`, branch `mg-genie-parameterize-synthetic-data` (verified read-only), mode `edit` + `allow_execute`. Continuation 0, first attempt. Skill: `ontology-agent-curation` (UC id `ontology_agent_curation` did not resolve through the skill loader; used the SDK checkout fallback `skills/ontology-agent-curation/SKILL.md`). SDK wheel 0.1.2 installed from the `sdk_wheels` volume.

## Inputs
* `ontology-metric-views/metric_views/manifest.json`: 4 views; `docs/registration/registration_results.md`: all 4 registered (so all 4 curated).
* `sdk_config.json`: `max_metric_views_per_agent` = 30; `config_warnings` = [] (no >30 warning).
* `docs/research/02_kpi_definitions.md`, `05_domain_subdomain_proposal.md` (agent/subdomain descriptions); `docs/context/00_source_inventory.md` (no supplemental inputs, so no extra business rules); `docs/data_profiles/data_model_summary.md`.

## Agent plan
`geniespace.plan_agents(mvs, max_per_agent=30)` (effective limit 30): 4 views <= 30, so **one agent** `mkgs_insurance_agent` with `mv_mkgs_insurance_{claims,exposure,premium,renewals}`. Plan used as returned.

## Agent content
* 9 sample questions, one view each, traced to research KPIs: GWP by line (premium), NWP + ceded premium ratio by underwriting year (premium, time), retention ratio by carrier (premium), incurred loss + IBNR by accident year (claims), paid to incurred ratio by claim status (claims, ratio), claim severity by loss type (claims), renewal retention rate by broker recommendation (renewals), RARC by renewal year (renewals), total sum insured by asset type and territory (exposure).
* 2 text instructions, each for something a metric view cannot express:
  1. Cross-view limit: line of business / sub line / broker / carrier / underwriting year live only on the premium view, and loss ratio, claim frequency and premium to sum insured rate are not computable, because every fact-to-policies join is `many_to_many` (session 04/05). Tells Genie to say so rather than combine views.
  2. Ambiguous term: "renewal retention rate" without a basis defaults to `Renewal Retention Rate (All Renewals)` and mentions the Decided variant (session 05 owner decision exposes both).
* 2 example SQLs, multi-step only, `MEASURE()` syntax: top-5 brokers by GWP (ranking); GWP change vs prior underwriting year by line (period-over-period, `LAG`). Both rendered with `resolved_target.json` passed `EXPLAIN` and ran (top broker Gallagher Re; Aviation 2023 GWP -11.3% vs 2022).
* Join specs: none. Every relationship in `data_model_summary.md` is `many_to_many`, and each view is a single fact with no join, so there is nothing safe to declare.

## Files
* `ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json`: written with the workspace import API (`RAW`, overwrite), read back, sha256 matches `space_to_json` (`9727541c...d234a3`). Tokenized: `${target_catalog}.${target_schema}.<view>`; no literal catalog, schema or warehouse id (regex check).
* `ontology-genie-agents/resources/genie_agents.yml`: template `ontology_agent` replaced by `mkgs_insurance_agent` (title "Specialty Insurance Agent", same warehouse, parent path, permissions; `file_path: ../.rendered/mkgs_insurance_agent.geniespace.json`). No placeholder agent file existed in `agents/` (only `.gitkeep`), so nothing to delete.
* `docs/domain_manifest.yml`: content from `geniespace.write_domain_manifest(plans, ..., descriptions)` (generated to /tmp, then written with the file tools). **Proposal only**: domain `mkgs_insurance`, subdomains claims / renewals / underwriting, all pointing at `mkgs_insurance_agent`. No domain-creation API called.
* Build output (gitignored, not committed): `ontology-genie-agents/.rendered/mkgs_insurance_agent.geniespace.json`, produced by the README render step required by plan task 5.

## Checks
| check | result |
|---|---|
| `validate_space` (in memory and on the file read back) | pass: [] |
| <= 30 views per agent, every view registered | pass: 4, all registered |
| No literal catalog / schema / warehouse id in committed agent files | pass |
| `geniespace render agents .rendered --params ../docs/registration/resolved_target.json --check` | pass: rc 0, "target schema and 4 identifiers resolve", no `${` left |
| Example SQL `EXPLAIN` on rendered SQL | pass: 2/2 |
| `bundle validate --strict --target dev` (ontology-genie-agents) | pass: Validation OK |

Note: the render CLI run from the serverless shell fails with `default auth: runtime: 'NoneType' object has no attribute 'parent_header'`; I ran the same `geniespace.main([...render... --check], ws=WorkspaceClient())` from Python instead. Session 09 will likely hit the same; run render from Python.

## Requests
None. For tuning (sessions 12+): once the policies grain is fixed and joins are added, drop instruction 1 and add line-of-business sample questions on claims / renewals.
