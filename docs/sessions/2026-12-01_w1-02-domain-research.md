# 2026-12-01 — Wave 1, Session 02: Domain Research & Glossary

Build run `491547792738296`, mode `edit` (allow_execute), branch `mg-genie-parameterize-synthetic-data` (verified from `.git/HEAD`). Continuation 0, no earlier status file.

## What was done
* Read the manifest, plan `plans/02_domain_research.md`, `PROJECT_MEMORY.md`, `docs/plans/INDEX.md`, `sdk_config.json` and `docs/inputs_report.md` (session 01). No `hi_genie/` folder at the project root.
* Skill: the UC skill `ontology_domain_research` could not be loaded by id through the skill loader; used the fallback `skills/ontology-domain-research/SKILL.md` in the SDK checkout, as the manifest scope allows.
* Metadata: one schema-scoped `information_schema.columns` query for the 4 source tables (50 columns, all with comments). No data scans.
* Web searches: **8 of 10** used (terminology, claims/reserving, KPI formulas, regulation, benchmarks, line-of-business definitions, renewal/claims KPI formulas, reserve/cession benchmarks).
* Wrote research docs 01-05 and 39 glossary term files with `pages.write_terms` (installed SDK wheel 0.1.2).

## Key findings and decisions
* Subdomains: `underwriting` (policies, exposures), `claims` (claims), `renewals` (renewals); `policies` is a shared hub dimension with home `underwriting`. Single agent expected (about 5 candidate views, limit 30).
* No earned premium or expense columns: Loss Ratio is a written-basis proxy (`Incurred to Written Premium Ratio`); Expense Ratio and Combined Ratio are not computable; Reserve Adequacy is not computable (single valuation, no triangles).
* Other proxies: Claim Frequency as `Claims per Policy`; `Premium to Sum Insured Rate` (rate on TSI, not rate on line). Each has a `Proxy:` line in its term file.
* Coded columns deferred to EDA (`## Values from EDA`, `values_from_eda: true`): line_of_business, sub_line, policy_status, asset_type, territory, classification, claim_status, severity, loss_type, renewal_status, broker_recommendation.
* Benchmarks: Lloyd's market combined ratio 86.9% (FY 2024), cession about 24.5% of GWP (FY 2023), Marsh global rate change −2% (Q4 2024); renewal retention, claim frequency, reporting lag and IBNR share benchmarks `not found`.
* Data is synthetic; `03` says so and lists the frameworks (Solvency II, NAIC SAP / Schedule P, IFRS 17, Lloyd's reporting standards) for vocabulary only.

## Files written
* `docs/research/01_domain_overview.md`, `02_kpi_definitions.md`, `03_regulatory_context.md`, `04_industry_benchmarks.md`, `05_domain_subdomain_proposal.md`
* `docs/semantics/*.md` — 39 term files (17 underwriting, 14 claims, 8 renewals)

## Checks
| Check | Result |
|---|---|
| Research docs 01-05 exist, each has `## Sources` with https links (01: 24, 02: 19, 03: 11, 04: 15, 05: 4 distinct URLs) | pass |
| `pages.parse_glossary('docs/semantics')` parses all 39 files | pass |
| Every term's subdomain is one of the 05 subdomains; every 05 glossary term has a file and vice versa; all related_terms resolve | pass |
| Every proxy KPI in 02 has a `Proxy:` line (loss_ratio, claim_frequency, premium_to_sum_insured_rate) | pass |
| No workspace hosts, user names, warehouse ids in files (table names only from `sdk_config.json`) | pass |
| Web searches <= 10 | pass (8) |

## Plan / skill conflict
The plan names `01_terminology.md` and `04_benchmarks.md`; the skill's output contract and checklist name `01_domain_overview.md` and `04_industry_benchmarks.md`. The skill names were used; both satisfy the wave gate ("01-04 research docs plus 05").

## Open questions for the owner / later sessions
* `policies.cedant_name`: insured or ceding insurer?
* `renewals.rate_change_pct`: risk-adjusted? percent or fraction? Which `renewal_status` value means bound? (session 04 EDA)
* Accept the written-basis loss ratio proxy? Create UC domain/subdomains (opt-in)?

## Requests
None.
