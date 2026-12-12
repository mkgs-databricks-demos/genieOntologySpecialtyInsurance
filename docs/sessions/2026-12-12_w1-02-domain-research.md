# Session 02 (wave 1) — Domain Research & Glossary

Date: 2026-12-12. Mode: edit (allow_execute). Skill: ontology-domain-research (UC id `ontology_domain_research` could not be loaded by the skill reader; used the SDK checkout fallback `skills/ontology-domain-research/SKILL.md`).

## What was done
* Read `sdk_config.json`, `PROJECT_MEMORY.md`, `docs/inputs_report.md`, plan 02, `docs/plans/INDEX.md`.
* Metadata only: one schema-scoped `information_schema.columns` query for the 6 source tables (no data scans).
* 8 web searches (budget 10): terminology, KPI formulas, funnel / RARC, triangles, regulatory frameworks, Lloyd's results, marine / aviation / construction benchmarks, funnel metric definitions. Stopped by stop rule 2 (each of 01-04 has 3+ sources; 38 terms sourced).
* Wrote 5 research docs and 38 glossary term files (via `pages.write_terms`, installed SDK wheel 0.1.2 from the SDK `sdk_wheels` volume into the session).

## Files
* `docs/research/01_domain_overview.md`, `02_kpi_definitions.md` (21 KPIs with formula/numerator/denominator/grain/time_period/proxy), `03_regulatory_context.md`, `04_industry_benchmarks.md` (7 `not found` rows), `05_domain_subdomain_proposal.md`.
* `docs/semantics/*.md`: 38 terms — underwriting 18, claims 16, renewals 4.

## Decisions
* Subdomains: `underwriting` (policies, submissions, exposures), `claims` (claims, claim_valuations), `renewals` (renewals). No shared dimension tables; `policies` is the hub fact table, home underwriting. One agent expected (6-8 views << 30).
* Ratios on an earned basis; expense ratio = (brokerage + other UW expenses) / earned premium (trade basis), statutory NWP basis noted.
* Proxy KPIs: Net Earned Premium, Net Loss Ratio (earned_premium * retention_ratio), Reserve Adequacy (held reserves vs later development). Each term file has a `Proxy:` line.
* Coded-column terms carry `## Values from EDA` / `values_from_eda: true` (writing_entity, submission, sum_insured, policy_status, claim_severity, claim_status, renewal_status); no code meanings guessed.

## Conflict noted
* Plan 02 names `01_terminology.md` and `04_benchmarks.md`; the skill output contract and checklist name `01_domain_overview.md` and `04_industry_benchmarks.md`. Used the skill names (the wave 1 gate only requires 01-04 docs plus `05_domain_subdomain_proposal.md`). Plan template should be aligned (owner request).

## Checks
* Research docs 01-05 exist, each with `## Sources` and https links (11, 12, 12, 12, 3): pass.
* `pages.parse_glossary('docs/semantics')` parsed 38/38: pass.
* Every term: domain mkgs_insurance, subdomain in 05, required sections, `Source tables:` line, a URL, listed in 05: pass.
* 05 assigns each of the 6 source tables to exactly one subdomain: pass.
* No workspace-specific identifiers (user, warehouse id, domain id, run id): pass.
* No Git commands, no deletions, no UC writes.

## For later sessions
* 04 (EDA): confirm `claims.incurred_amount = paid_amount + reserve_amount` (IBNR separate) and report coded values for the columns listed in the `## Values from EDA` sections.
* 05 (MV synthesis): open questions in `02` on quote / hit ratio denominators (pending Quoted, Not Taken) and renewal retention (exclude Quoted).
