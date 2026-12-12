---
term: Reserve Development
synonyms: [prior year development, PYD, favorable development, adverse development, reserve release]
domain: mkgs_insurance
subdomain: claims
related_terms: [Case Reserve, IBNR, Reserve Adequacy]
sources: ['https://www.casact.org/abstract/loss-reserve-testing-report-year-approach', 'https://www.lloyds.com/insights/media-centre/press-releases/lloyds-announces-full-year-results-2025']
---
## Definition

The change in estimated losses for prior accident years between valuations; favorable when reserves were redundant, adverse when deficient ([CAS: Loss Reserve Testing, A Report Year Approach](https://www.casact.org/abstract/loss-reserve-testing-report-year-approach)). Lloyd's prior-year releases improved its 2025 combined ratio by 1.7 points ([Lloyd's FY2025 results](https://www.lloyds.com/insights/media-centre/press-releases/lloyds-announces-full-year-results-2025)).

## Business context

Leadership and reserving actuaries watch it as a signal of reserving strength.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claim_valuations

sum(incurred_to_date) at the later valuation_date - sum(incurred_to_date) at the earlier one, for accident years before the current year; positive = adverse.
