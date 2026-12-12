---
term: Gross Written Premium
synonyms: [GWP, gross premium written, gross premiums written]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Net Written Premium, Ceded Premium, Earned Premium]
sources: ['https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145']
---
## Definition

Written insurance premiums, gross of reinsurance and acquisition costs ([Lloyd's Annual Report glossary](https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145)).

## Business context

The headline volume measure for the book; underwriters and portfolio managers track it against plan by line, class, broker and writing entity.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

sum(gwp) over policies, by underwriting_year (year of account) or inception_date. Amounts in USD.
