---
term: Net Written Premium
synonyms: [NWP, net premium written, net premiums written]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Gross Written Premium, Ceded Premium, Retention Ratio]
sources: ['https://assets.lloyds.com/assets/y3078/1/y3078.pdf#page=71', 'https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23']
---
## Definition

Premium written net of reinsurance: gross written premium less ceded premium ([Lloyd's Market Bulletin Y3078](https://assets.lloyds.com/assets/y3078/1/y3078.pdf#page=71)).

## Business context

Shows the premium the carrier keeps after outwards reinsurance; it is the denominator of NAIC statutory expense ratios.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

sum(nwp) over policies (nwp = gwp - ceded_premium).
