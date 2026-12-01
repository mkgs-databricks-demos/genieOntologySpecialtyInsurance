---
term: Claim Frequency
synonyms: [frequency, Claims per Policy]
domain: mkgs_insurance
subdomain: claims
related_terms: [Claim Severity, Exposure]
sources: ['https://www.irmi.com/articles/expert-commentary/measuring-exposure-in-business-insurance']
---
## Definition

Claim count divided by exposure units ([IRMI - Measuring Exposure in Business Insurance](https://www.irmi.com/articles/expert-commentary/measuring-exposure-in-business-insurance)).

## Business context

With severity, explains loss ratio movements.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims, hls_fde_dev.specialty_insurance.policies

Proxy: claims per policy, not per exposure unit; name `Claims per Policy`.

count(claims.claim_id) / count(distinct policies.policy_id).
