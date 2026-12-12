---
term: Policy Status
synonyms: [policy state]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Earned Premium]
sources: ['https://content.naic.org/glossary-insurance-terms?id=37']
---
## Definition

The lifecycle state of a policy at the as-of date; premium for the expired part of the period is earned ([NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms?id=37)).

## Business context

Filters in-force versus expired or cancelled business.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

policy_status, with cancellation_date and expiry_date.

## Values from EDA

values_from_eda: true
Coded column: policies.policy_status.
