---
term: Case Reserve
synonyms: [outstanding reserve, outstanding loss, OS reserve]
domain: mkgs_insurance
subdomain: claims
related_terms: [Incurred Loss, IBNR, IBNR to Case Reserve Ratio]
sources: ['https://www.irmi.com/glossary?page=195', 'https://www.lloyds.com/help/glossary-and-acronyms']
---
## Definition

An estimate of the amount for which a particular reported claim will be settled ([IRMI Glossary](https://www.irmi.com/glossary?page=195)).

## Business context

Claims handlers set case reserves; actuaries test their adequacy.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims

sum(reserve_amount).
