---
term: Loss Ratio
synonyms: [incurred loss ratio, claims ratio, Incurred to Written Premium Ratio]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Incurred Loss, Gross Written Premium, Combined Ratio]
sources: ['https://content.naic.org/glossary-insurance-terms', 'https://content.naic.org/sites/default/files/inline-files/Profitability%20Formulas%202022.pdf#page=3']
---
## Definition

Incurred losses as a percentage of earned premium ([NAIC Glossary](https://content.naic.org/glossary-insurance-terms); [NAIC Profitability Formulas](https://content.naic.org/sites/default/files/inline-files/Profitability%20Formulas%202022.pdf#page=3)).

## Business context

The core underwriting profitability measure; underwriters and actuaries compare it by line, facility and underwriting year.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims, hls_fde_dev.specialty_insurance.policies

Proxy: written basis - the tables hold no earned premium, so the measure is incurred over gross written premium and is named `Incurred to Written Premium Ratio`.

sum(claims.incurred_amount) / sum(policies.gwp), joined on policy_id; aggregate premium at policy grain before dividing so claims do not duplicate premium.
