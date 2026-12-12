---
term: Earned Premium
synonyms: [gross earned premium, premium earned, GEP]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Gross Written Premium, Gross Loss Ratio, Expense Ratio]
sources: ['https://content.naic.org/glossary-insurance-terms?id=37', 'https://www.irmi.com/glossary']
---
## Definition

The portion of premium that applies to the expired part of the policy period ([NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms?id=37); [IRMI Glossary](https://www.irmi.com/glossary)).

## Business context

The denominator of loss, expense and combined ratios on an earned basis.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

sum(earned_premium): gross premium earned pro rata from inception to the earlier of the as-of date, expiry or cancellation.
