---
term: Gross Loss Ratio
synonyms: [loss ratio, incurred loss ratio, claims ratio]
domain: mkgs_insurance
subdomain: claims
related_terms: [Incurred Loss, Earned Premium, Combined Ratio, Net Loss Ratio]
sources: ['https://content.naic.org/glossary-insurance-terms?id=37', 'https://www.irmi.com/term/insurance-definitions/incurred-loss-ratio']
---
## Definition

Incurred losses as a percentage of earned premium ([NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms?id=37); [IRMI: incurred loss ratio](https://www.irmi.com/term/insurance-definitions/incurred-loss-ratio)).

## Business context

The core profitability KPI for underwriters, class managers and leadership.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims, hls_fde_dev.specialty_insurance.policies

sum(claims.incurred_amount) / sum(policies.earned_premium), joined on policy_id and aggregated to the same cohort before dividing (many claims per policy).

Unit: the ratio is a 0-1 fraction (0.55 = 55%). This also holds when a question asks for losses, including incurred to date by valuation, "as a percentage of" earned premium: return the fraction, never multiply by 100.
