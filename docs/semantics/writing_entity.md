---
term: Writing Entity
synonyms: [syndicate, carrier entity, underwriting entity, insurance company]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Gross Written Premium, Broker]
sources: ['https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145']
---
## Definition

The group entity (a syndicate managed by a managing agent, or an insurance company) that wrote the policy ([Lloyd's Annual Report glossary](https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145)).

## Business context

Lets leadership split results between the syndicate and company platforms.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

writing_entity dimension on policies.

## Values from EDA

values_from_eda: true
Coded column: policies.writing_entity (entity names observed in EDA).
