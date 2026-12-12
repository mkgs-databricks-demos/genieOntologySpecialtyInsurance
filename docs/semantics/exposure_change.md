---
term: Exposure Change
synonyms: [exposure movement, volume change]
domain: mkgs_insurance
subdomain: renewals
related_terms: [Risk-Adjusted Rate Change, Sum Insured]
sources: ['https://assets.lloyds.com/media/e126b824-ba7d-4312-998a-8541031d60ed/Y3844.pdf#page=14']
---
## Definition

The change in insured exposure versus the expiring policy; business plans report it alongside rate change ([Lloyd's Franchise Standards Y3844](https://assets.lloyds.com/media/e126b824-ba7d-4312-998a-8541031d60ed/Y3844.pdf#page=14)).

## Business context

Separates premium growth from rate and from exposure.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.renewals

sum(exposure_change_pct * prior_gwp) / sum(prior_gwp), in percent.
