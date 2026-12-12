---
term: Submission
synonyms: [broker submission, new business submission, risk submission]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Quote Ratio, Hit Ratio, Broker]
sources: ['https://docs.guidewire.com/cloud/pc/202511/cloudapibf/cloudAPI/topics/122-PCjobTypes/01-submissions/c_submissions.html']
---
## Definition

A request for cover sent by a broker to underwriting; it can be quoted and then reaches an end state such as bound, declined or withdrawn ([Guidewire PolicyCenter: Submissions](https://docs.guidewire.com/cloud/pc/202511/cloudapibf/cloudAPI/topics/122-PCjobTypes/01-submissions/c_submissions.html)).

## Business context

The top of the underwriting funnel, tracked for capacity planning and broker performance.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.submissions

count(submission_id) by received_date, submission_type, line_of_business, broker_name.

## Values from EDA

values_from_eda: true
Coded columns: submissions.submission_status, submissions.submission_type.
