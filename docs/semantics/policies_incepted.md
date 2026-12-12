---
term: Policies Incepted
synonyms: [new policies incepted, policies written, inceptions, policies starting]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Policy Status, Underwriting Year, Gross Written Premium]
sources: ['https://content.naic.org/glossary-insurance-terms?id=37']
---
## Definition

The number of policies whose period of cover starts (incepts) in a period, counted by inception date. It includes both new business and renewal policies ([NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms?id=37)).

## Business context

Underwriters and portfolio managers track inceptions per month or quarter to see how much business the book writes. "New policies incepted" means all policies that incepted in the period, new and renewal alike. Treat it as new business only (excluding renewals) when the question contrasts new business with renewals.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

count(distinct policy_id) grouped by the inception month or quarter, with no renewal_flag filter (metric view dimension `Is Renewal Policy`) unless the question contrasts new business with renewals.
