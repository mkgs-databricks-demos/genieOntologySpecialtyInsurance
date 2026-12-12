---
term: Risk-Adjusted Rate Change
synonyms: [RARC, rate change, price change, risk adjusted rate]
domain: mkgs_insurance
subdomain: renewals
related_terms: [Exposure Change, Renewal Retention]
sources: ['https://assets.lloyds.com/assets/pdf-performance-management-pmdr-underwriters-guide/1/pdf-performance-management-PMDR-Underwriters-Guide.pdf#page=8', 'https://assets.lloyds.com/media/0890a3df-2824-4447-b3cf-6e037276ba2b/pdf-minimum-standards-MS3-Price-and-Rate-Monitoring.pdf#page=10']
---
## Definition

The underlying change in price allowing for exposure change: (price this year - price for this year's coverage last year) / price for this year's coverage last year; it applies to renewal business only ([Lloyd's PMDR Underwriters Guide](https://assets.lloyds.com/assets/pdf-performance-management-pmdr-underwriters-guide/1/pdf-performance-management-PMDR-Underwriters-Guide.pdf#page=8)).

## Business context

Lloyd's requires rate monitoring on renewals reviewed at least quarterly ([Lloyd's MS3]({U['MS3']})).

## Data usage

Source tables: hls_fde_dev.specialty_insurance.renewals

sum(rate_change_pct * prior_gwp) / sum(prior_gwp), in percent.
