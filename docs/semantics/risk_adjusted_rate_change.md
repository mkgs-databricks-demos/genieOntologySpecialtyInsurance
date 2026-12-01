---
term: Risk Adjusted Rate Change
synonyms: [RARC, rate change, pure rate change]
domain: mkgs_insurance
subdomain: renewals
related_terms: [Exposure Change, Gross Premium Change at Renewal]
sources: ['https://assets.lloyds.com/media/0890a3df-2824-4447-b3cf-6e037276ba2b/pdf-minimum-standards-MS3-Price-and-Rate-Monitoring.pdf#page=10', 'https://assets.lloyds.com/assets/y3318/1/Y3318.pdf#page=5']
---
## Definition

(Price charged this year - price for this year's coverage last year) / price for this year's coverage last year ([Lloyd's MS3](https://assets.lloyds.com/media/0890a3df-2824-4447-b3cf-6e037276ba2b/pdf-minimum-standards-MS3-Price-and-Rate-Monitoring.pdf#page=10); [Lloyd's Y3318](https://assets.lloyds.com/assets/y3318/1/Y3318.pdf#page=5)).

## Business context

The standard Lloyd's measure of pricing momentum, separating rate from exposure change.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.renewals

sum(rate_change_pct * prior_gwp) / sum(prior_gwp) (premium-weighted). Confirm in EDA whether rate_change_pct is a percent or a fraction and whether it is risk-adjusted.
