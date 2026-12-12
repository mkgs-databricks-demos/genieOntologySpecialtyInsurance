---
term: Claim Severity
synonyms: [severity band, loss size band]
domain: mkgs_insurance
subdomain: claims
related_terms: [Incurred Loss]
sources: ['https://content.naic.org/glossary-insurance-terms']
---
## Definition

The size band of a claim by ultimate gross amount; severity complements claim frequency in loss analysis ([NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms)).

## Business context

Separates attritional from large and catastrophic losses.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims

severity band per claim; loss_type gives the event category.

## Values from EDA

values_from_eda: true
Coded columns: claims.severity, claims.loss_type.
