---
term: Reinsurance Recoverable
synonyms: [RI recoverable, reinsurance recoveries, recoverables]
domain: mkgs_insurance
subdomain: claims
related_terms: [Quota Share, Excess of Loss, Net Loss Ratio]
sources: ['https://content.naic.org/sites/default/files/publication-app-manual.pdf#page=473']
---
## Definition

The amount due from reinsurers on incurred losses under quota share and excess of loss treaties ([NAIC Accounting Practices and Procedures Manual](https://content.naic.org/sites/default/files/publication-app-manual.pdf#page=473)).

## Business context

Links gross to net results; the outwards team checks recoveries by treaty.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims, hls_fde_dev.specialty_insurance.claim_valuations

sum(claims.ri_recoverable); net_incurred = incurred_amount - ri_recoverable.
