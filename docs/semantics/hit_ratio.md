---
term: Hit Ratio
synonyms: [quote to bind ratio, bind ratio, conversion rate, strike rate]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Quote Ratio, Submission, Broker]
sources: ['https://docs.guidewire.com/cloud/explore/app/usingExplore/topics/r_predict_bim_content.html']
---
## Definition

Policies bound divided by quotes issued, also called the quote to bind ratio ([Guidewire Explore: quote to bind ratio](https://docs.guidewire.com/cloud/explore/app/usingExplore/topics/r_predict_bim_content.html)).

## Business context

Shows price competitiveness and broker relationship strength by class and broker.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.submissions

count(submissions where submission_status = 'Bound') / count(submissions where quoted_gwp is not null).
