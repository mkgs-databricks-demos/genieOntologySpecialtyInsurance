# UC Pages Dry Run

* Build run: 1030846869071299 (wave 4, session 07), 2026-12-12T14:13Z UTC
* Call: `genie_ontology_modeled_knowledge_sdk.pages.upsert_pages(terms, RestPagesClient(ws), domain_id=<sdk_config.json pages_domain_id>, dry_run=True)` (SDK wheel 0.1.2)
* Inputs: `docs/semantics/` (38 terms parsed). `docs/context/glossary_candidates/` does not exist (session 03 had no supplemental inputs), so there was nothing to merge.
* Domain: `mkgs_insurance` (`pages_domain_id` a85c5b1d-d636-496f-86f4-df97cb929cf8). It held 0 pages before this run.
* Result: 38 planned creates, 0 updates, 0 errors.
* 7 terms have same-title pages in other Discover domains (`collision_other_domain`). This is for information only: titles are matched inside the target domain only, and pages in other domains are never written.

| Term | Subdomain (proposed) | Planned action | Fields | Other-domain same-title pages |
|---|---|---|---|---|
| Accident Year | claims | create | display_name, description, synonyms, body | 0 |
| Acquisition Cost Ratio | underwriting | create | display_name, description, synonyms, body | 0 |
| Age-to-Age Factor | claims | create | display_name, description, synonyms, body | 0 |
| Broker | underwriting | create | display_name, description, synonyms, body | 0 |
| Case Reserve | claims | create | display_name, description, synonyms, body | 3 |
| Ceded Premium | underwriting | create | display_name, description, synonyms, body | 0 |
| Ceded Premium Ratio | underwriting | create | display_name, description, synonyms, body | 0 |
| Claim Severity | claims | create | display_name, description, synonyms, body | 1 |
| Claim Status | claims | create | display_name, description, synonyms, body | 0 |
| Combined Ratio | claims | create | display_name, description, synonyms, body | 5 |
| Development Age | claims | create | display_name, description, synonyms, body | 0 |
| Earned Premium | underwriting | create | display_name, description, synonyms, body | 2 |
| Excess of Loss | claims | create | display_name, description, synonyms, body | 0 |
| Expense Ratio | underwriting | create | display_name, description, synonyms, body | 2 |
| Exposure Change | renewals | create | display_name, description, synonyms, body | 0 |
| Gross Loss Ratio | claims | create | display_name, description, synonyms, body | 0 |
| Gross Written Premium | underwriting | create | display_name, description, synonyms, body | 0 |
| Hit Ratio | underwriting | create | display_name, description, synonyms, body | 0 |
| IBNR | claims | create | display_name, description, synonyms, body | 2 |
| Incurred Loss | claims | create | display_name, description, synonyms, body | 4 |
| Net Earned Premium | underwriting | create | display_name, description, synonyms, body | 0 |
| Net Loss Ratio | claims | create | display_name, description, synonyms, body | 0 |
| Net Written Premium | underwriting | create | display_name, description, synonyms, body | 0 |
| Paid Loss | claims | create | display_name, description, synonyms, body | 0 |
| Policy Status | underwriting | create | display_name, description, synonyms, body | 0 |
| Quota Share | underwriting | create | display_name, description, synonyms, body | 0 |
| Quote Ratio | underwriting | create | display_name, description, synonyms, body | 0 |
| Reinsurance Recoverable | claims | create | display_name, description, synonyms, body | 0 |
| Renewal Retention | renewals | create | display_name, description, synonyms, body | 0 |
| Renewal Status | renewals | create | display_name, description, synonyms, body | 0 |
| Reserve Adequacy | claims | create | display_name, description, synonyms, body | 0 |
| Reserve Development | claims | create | display_name, description, synonyms, body | 0 |
| Retention Ratio | underwriting | create | display_name, description, synonyms, body | 0 |
| Risk-Adjusted Rate Change | renewals | create | display_name, description, synonyms, body | 0 |
| Submission | underwriting | create | display_name, description, synonyms, body | 0 |
| Sum Insured | underwriting | create | display_name, description, synonyms, body | 0 |
| Underwriting Year | underwriting | create | display_name, description, synonyms, body | 0 |
| Writing Entity | underwriting | create | display_name, description, synonyms, body | 0 |
