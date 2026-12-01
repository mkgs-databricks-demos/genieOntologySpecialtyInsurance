---
term: IBNR
synonyms: [incurred but not reported, IBNR reserve, IBNR estimate]
domain: mkgs_insurance
subdomain: claims
related_terms: [Case Reserve, Ultimate Loss, IBNR to Case Reserve Ratio]
sources: ['https://content.naic.org/glossary-insurance-terms', 'https://www.lloyds.com/help/glossary-and-acronyms']
---
## Definition

A reserve for claims that have occurred but have not been reported to the insurer at the reporting date ([NAIC Glossary](https://content.naic.org/glossary-insurance-terms); [Lloyd's glossary](https://www.lloyds.com/help/glossary-and-acronyms)).

## Business context

Large in long-tail specialty lines; part of the liability for incurred claims.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims

sum(ibnr_estimate).
