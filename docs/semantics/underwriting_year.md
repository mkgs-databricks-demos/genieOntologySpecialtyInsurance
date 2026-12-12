---
term: Underwriting Year
synonyms: [year of account, YOA, policy year, UW year]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Accident Year, Gross Written Premium]
sources: ['https://assets.lloyds.com/media/5e128cbf-4675-4679-9e52-74dd052d160d/SRA0510c.pdf#page=55']
---
## Definition

The year of account to which premium is allocated, based on the policy inception date ([Lloyd's syndicate accounts, accounting policies](https://assets.lloyds.com/media/5e128cbf-4675-4679-9e52-74dd052d160d/SRA0510c.pdf#page=55)).

## Business context

The main cohort for premium, loss ratio and development analysis in the London market.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies, hls_fde_dev.specialty_insurance.claims, hls_fde_dev.specialty_insurance.claim_valuations

underwriting_year (year of inception) on each table; join claims to policies on policy_id.
