---
term: Renewal Status
synonyms: [renewal outcome, renewal stage]
domain: mkgs_insurance
subdomain: renewals
related_terms: [Renewal Retention Rate]
sources: ['https://assets.lloyds.com/media/0890a3df-2824-4447-b3cf-6e037276ba2b/pdf-minimum-standards-MS3-Price-and-Rate-Monitoring.pdf#page=10']
---
## Definition

The outcome or stage of a renewal (for example quoted, bound, declined or lost), which Lloyd's rate monitoring tracks per renewal ([Lloyd's MS3](https://assets.lloyds.com/media/0890a3df-2824-4447-b3cf-6e037276ba2b/pdf-minimum-standards-MS3-Price-and-Rate-Monitoring.pdf#page=10)).

## Business context

Drives retention and competitor-loss analysis.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.renewals

renewal_status (filter / dimension); competing_carrier for lost business.

## Values from EDA

values_from_eda: true

Columns: renewal_status. Code meanings are confirmed from the deep EDA profiles (`## Coded values`) before publishing.
