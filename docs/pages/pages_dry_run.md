# UC Pages Dry Run — mkgs_insurance

Session 07 (wave 4), build run `491547792738296`. `upsert_pages(terms, RestPagesClient(ws), domain_id=<pages_domain_id>, dry_run=True)` with the installed SDK wheel `genie_ontology_modeled_knowledge_sdk` 0.1.2. Read-only.

* Inputs: `docs/semantics/` (39 term files, all parsed). `docs/context/glossary_candidates/` does not exist (session 03 found no supplemental inputs), so there was nothing to merge.
* Domain: `sdk_config.json` `pages_domain_id` (Discover domain `mkgs_insurance`). The domain had no pages before this run.
* Planned: 39 creates, 0 updates, 0 errors. Subdomains: underwriting 17, claims 14, renewals 8.
* Same-title pages exist in other domains for 12 terms (`collision_other_domain`). The SDK never updates pages outside the target domain; these are informational only.

| term | planned action | subdomain | same-title pages in other domains (never touched) |
|---|---|---|---|
| Broker Recommendation | created | renewals | 0 |
| Broking Facility | created | underwriting | 0 |
| Case Reserve | created | claims | 3 |
| Cedant | created | underwriting | 0 |
| Ceded Premium | created | underwriting | 0 |
| Ceded Premium Ratio | created | underwriting | 0 |
| Claim Frequency | created | claims | 3 |
| Claim Severity | created | claims | 1 |
| Claim Status | created | claims | 0 |
| Combined Ratio | created | underwriting | 5 |
| Deductible | created | underwriting | 0 |
| Expense Ratio | created | underwriting | 2 |
| Exposure | created | underwriting | 1 |
| Exposure Change | created | renewals | 0 |
| Gross Premium Change at Renewal | created | renewals | 0 |
| Gross Written Premium | created | underwriting | 0 |
| IBNR | created | claims | 2 |
| IBNR to Case Reserve Ratio | created | claims | 0 |
| Incurred Loss | created | claims | 4 |
| Line of Business | created | underwriting | 1 |
| Loss Ratio | created | underwriting | 7 |
| Loss Type | created | claims | 0 |
| Net Written Premium | created | underwriting | 0 |
| Paid Loss | created | claims | 0 |
| Paid to Incurred Ratio | created | claims | 0 |
| Policy Status | created | underwriting | 0 |
| Premium Renewal Retention Rate | created | renewals | 0 |
| Premium to Sum Insured Rate | created | underwriting | 0 |
| Prior Three Year Loss Ratio | created | renewals | 0 |
| Renewal Retention Rate | created | renewals | 0 |
| Renewal Status | created | renewals | 0 |
| Reporting Lag | created | claims | 0 |
| Reserve Adequacy | created | claims | 0 |
| Retention Ratio | created | underwriting | 0 |
| Risk Adjusted Rate Change | created | renewals | 0 |
| Risk Score | created | underwriting | 1 |
| Severity Classification | created | claims | 0 |
| Sum Insured | created | underwriting | 0 |
| Ultimate Loss | created | claims | 1 |
