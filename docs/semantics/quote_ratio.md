---
term: Quote Ratio
synonyms: [submission to quote ratio, quote rate]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Submission, Hit Ratio]
sources: ['https://docs.guidewire.com/cloud/pc/202511/cloudapibf/cloudAPI/topics/122-PCjobTypes/01-submissions/c_submissions.html']
---
## Definition

Quotes issued divided by submissions received; submissions move from quoted to bound, declined or withdrawn ([Guidewire PolicyCenter: Submissions](https://docs.guidewire.com/cloud/pc/202511/cloudapibf/cloudAPI/topics/122-PCjobTypes/01-submissions/c_submissions.html)). No regulator formula exists; this is market practice.

## Business context

Measures underwriting appetite and triage: a low ratio means many submissions are declined without a quote.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.submissions

count(submissions where quoted_gwp is not null) / count(submissions).
