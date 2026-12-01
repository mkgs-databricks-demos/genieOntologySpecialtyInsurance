---
term: Policy Status
synonyms: [contract status]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Gross Written Premium]
sources: ['https://assets.lloyds.com/media-651c0e64-c1d0-4f97-90f7-883c69fe2ef2/b52b8b28-d1dc-42ad-b471-9df868576b56/pdf-reporting-standards-lloyds-coverholder-reporting-standards-user-guide-V52.pdf#page=35']
---
## Definition

The lifecycle state of a policy, as reported in Lloyd's risk bordereaux ([Lloyd's Coverholder Reporting Standards](https://assets.lloyds.com/media-651c0e64-c1d0-4f97-90f7-883c69fe2ef2/b52b8b28-d1dc-42ad-b471-9df868576b56/pdf-reporting-standards-lloyds-coverholder-reporting-standards-user-guide-V52.pdf#page=35)).

## Business context

Used to filter in-force versus expired or cancelled business.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

policy_status (filter / dimension).

## Values from EDA

values_from_eda: true

Columns: policy_status. Code meanings are confirmed from the deep EDA profiles (`## Coded values`) before publishing.
