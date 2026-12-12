---
term: Combined Ratio
synonyms: [COR, underwriting combined ratio, trade combined ratio]
domain: mkgs_insurance
subdomain: claims
related_terms: [Gross Loss Ratio, Expense Ratio]
sources: ['https://content.naic.org/glossary-insurance-terms', 'https://www.lloyds.com/insights/media-centre/press-releases/lloyds-announces-full-year-results-2025']
---
## Definition

The loss ratio plus the expense ratio, an indicator of underwriting profitability ([NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms)). Lloyd's reported a market combined ratio of 87.6% for 2025 ([Lloyd's FY2025 results](https://www.lloyds.com/insights/media-centre/press-releases/lloyds-announces-full-year-results-2025)).

## Business context

Below 100% means an underwriting profit; reviewed against plan by class.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims, hls_fde_dev.specialty_insurance.policies

(sum(claims.incurred_amount) + sum(policies.brokerage_commission + policies.other_uw_expenses)) / sum(policies.earned_premium), earned basis.
