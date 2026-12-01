---
term: Claim Status
synonyms: [claim state]
domain: mkgs_insurance
subdomain: claims
related_terms: [Case Reserve, Paid Loss]
sources: ['https://assets.lloyds.com/media-651c0e64-c1d0-4f97-90f7-883c69fe2ef2/b52b8b28-d1dc-42ad-b471-9df868576b56/pdf-reporting-standards-lloyds-coverholder-reporting-standards-user-guide-V52.pdf#page=35']
---
## Definition

The lifecycle state of a claim, as reported in Lloyd's claims bordereaux ([Lloyd's Coverholder Reporting Standards](https://assets.lloyds.com/media-651c0e64-c1d0-4f97-90f7-883c69fe2ef2/b52b8b28-d1dc-42ad-b471-9df868576b56/pdf-reporting-standards-lloyds-coverholder-reporting-standards-user-guide-V52.pdf#page=35)).

## Business context

Used to separate open, closed and reopened claims.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims

claim_status (filter / dimension).

## Values from EDA

values_from_eda: true

Columns: claim_status. Code meanings are confirmed from the deep EDA profiles (`## Coded values`) before publishing.
