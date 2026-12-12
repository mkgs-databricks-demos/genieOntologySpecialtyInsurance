# 01 Domain Overview and Terminology — mkgs_insurance

## Summary
The domain is underwriting analytics for one specialty carrier's own book across Marine, Aviation and Construction, written through the group's writing entities (a Lloyd's-style syndicate and insurance companies) and distributed by brokers. The core entities are submissions, policies, insured exposures, outwards reinsurance, claims with quarterly valuations, and renewals. Terminology follows the London / Lloyd's market (year of account, binding authority, managing agent) and standard P&C usage (written vs earned premium, case reserve, IBNR). Development analysis follows the actuarial triangle conventions of the Casualty Actuarial Society.

## Findings

### Premium terms
* **Gross written premium (GWP)**: written insurance premiums, gross of reinsurance and acquisition costs ([Lloyd's Annual Report glossary](https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145)).
* **Net written premium (NWP)**: premium written net of reinsurance, i.e. gross premium less ceded premium ([Lloyd's Market Bulletin Y3078](https://assets.lloyds.com/assets/y3078/1/y3078.pdf#page=71)).
* **Ceded premium**: the amount of premium used to purchase reinsurance ([NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms)).
* **Earned premium**: the portion of premium that applies to the expired part of the policy period ([NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms?id=37); [IRMI Glossary](https://www.irmi.com/glossary)). **Unearned premium** is the part of written premium expected to be earned after the reporting date ([IRMI Glossary](https://www.irmi.com/glossary)).

### Period terms
* **Year of account / underwriting year**: Lloyd's allocates gross premiums to years of account on the basis of the policy inception date; business under binding authorities or lineslips follows the year the arrangement incepts ([Lloyd's syndicate accounts, accounting policies](https://assets.lloyds.com/media/5e128cbf-4675-4679-9e52-74dd052d160d/SRA0510c.pdf#page=55)).
* **Accident year**: losses grouped by the year the loss occurred; the Lloyd's accident year ratio uses claims occurring in the year against premium earned in the year ([Lloyd's Annual Report glossary](https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145); [NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms)).

### Market structure
* **Syndicate / managing agent**: a syndicate underwrites through its members and is managed by a managing agent ([Lloyd's Annual Report glossary](https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145)). In this book the **writing entity** is the syndicate or insurance company that wrote the policy.
* **Broker**: Lloyd's business is placed by brokers with managing agents ([Lloyd's underwriting requirements](https://www.lloyds.com/market-resources/requirements-and-standards/lloyds-requirements-of-the-council/operating-at-lloyds/Underwriting/underwriting)).
* **Binding authority / facility**: an agreement under which a managing agent delegates authority to a coverholder to bind contracts on behalf of the syndicate ([Lloyd's contracts of delegated authority](https://www.lloyds.com/market-resources/requirements-and-standards/lloyds-requirements-of-the-council/operating-at-lloyds/intermediaries/contracts)).
* **Cedant**: in reinsurance the ceding company transfers risk to a reinsurer ([NAIC Accounting Practices and Procedures Manual](https://content.naic.org/sites/default/files/publication-app-manual.pdf#page=473)). In the source tables, `cedant_name` is the insured client the broker places on behalf of (column comment), so it is used as the insured, not as a reinsurance cedant.

### Reinsurance
* **Quota share**: proportional reinsurance where the reinsurer takes a fixed percentage of premium and loss on each risk ([NAIC Accounting Practices and Procedures Manual](https://content.naic.org/sites/default/files/publication-app-manual.pdf#page=473)).
* **Excess of loss**: the reinsurer indemnifies loss above a retention, subject to a limit ([NAIC Accounting Practices and Procedures Manual](https://content.naic.org/sites/default/files/publication-app-manual.pdf#page=473)).

### Claims and reserving
* **Incurred losses**: losses paid plus reserves ([Lloyd's Annual Report glossary](https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145)).
* **IBNR**: an estimate set aside for claims that have occurred but are not yet reported ([NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms)).
* **Development triangle**: experience period (accident, policy or underwriting year) on one axis and age / maturity in months on the other ([Friedland, Estimating Unpaid Claims Using Basic Techniques, CAS](https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=60)).
* **Age-to-age (link ratio) factor** and **chain ladder**: the development technique computes age-to-age factors from the cumulative triangle and projects ultimate claims ([Friedland, CAS](https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=90); [Friedland, CAS](https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=91)).

### Submission funnel
* Submissions move through quoted to end states such as bound, declined or withdrawn ([Guidewire PolicyCenter: Submissions](https://docs.guidewire.com/cloud/pc/202511/cloudapibf/cloudAPI/topics/122-PCjobTypes/01-submissions/c_submissions.html)).

### Stakeholders
Underwriters, class and portfolio managers, pricing and reserving actuaries, claims managers, the outwards reinsurance team and underwriting leadership (from `sdk_config.json` `domain_context`). Lloyd's oversight focuses on syndicate business plans and performance against plan ([Lloyd's business plans and performance monitoring](https://www.lloyds.com/market-resources/requirements-and-standards/lloyds-requirements-of-the-council/operating-at-lloyds/underwriting/business-plans-and-performance-monitoring)).

### Standard data models
No single public specialty data model was cited in this session. Statutory loss development data follow NAIC Schedule P paid and incurred triangles by accident year ([CAS: Loss Reserving Data Pulled from NAIC Schedule P](https://www.casact.org/publications-research/research/research-resources/loss-reserving-data-pulled-naic-schedule-p)).

## Relevance to the source tables
| Finding | Table / column | How it is used (measure, dimension, filter, page) |
|---|---|---|
| GWP, NWP, ceded premium, earned premium | `policies.gwp`, `nwp`, `ceded_premium`, `earned_premium` | measures; glossary pages |
| Year of account | `policies.underwriting_year`, `claims.underwriting_year`, `claim_valuations.underwriting_year` | dimension |
| Accident year | `claims.accident_year`, `claim_valuations.accident_year` | dimension (triangles) |
| Writing entity, broker, facility | `policies.writing_entity`, `broker_name`, `facility_name` | dimensions |
| Quota share / XoL recoveries | `policies.retention_ratio`, `claims.ri_recoverable`, `net_incurred` | measures (net results) |
| Incurred = paid + case reserve; IBNR | `claims.incurred_amount`, `paid_amount`, `reserve_amount`, `ibnr_estimate` | measures |
| Development age | `claim_valuations.development_months`, `valuation_date` | dimension (triangle columns) |
| Submission funnel states | `submissions.submission_status`, `quoted_gwp` | filters for quote / hit ratio |
| Sum insured, territory, asset type | `exposures.*` | measures and dimensions |

## Open questions
* Whether `claims.incurred_amount` includes IBNR (column comment says paid + case reserve only; IBNR is a separate column). Session 04 EDA should confirm `incurred_amount = paid_amount + reserve_amount`.
* Whether `facility_name` denotes a binding authority (delegated) or an open-market program.

## Sources
1. [Lloyd's Annual Report glossary](https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145) — Lloyd's, 2010
2. [Lloyd's Market Bulletin Y3078](https://assets.lloyds.com/assets/y3078/1/y3078.pdf#page=71) — Lloyd's
3. [Lloyd's syndicate accounts, accounting policies](https://assets.lloyds.com/media/5e128cbf-4675-4679-9e52-74dd052d160d/SRA0510c.pdf#page=55) — Lloyd's
4. [NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms) — NAIC
5. [NAIC Accounting Practices and Procedures Manual](https://content.naic.org/sites/default/files/publication-app-manual.pdf#page=473) — NAIC, 2026
6. [IRMI Glossary](https://www.irmi.com/glossary) — IRMI
7. [Lloyd's contracts of delegated authority](https://www.lloyds.com/market-resources/requirements-and-standards/lloyds-requirements-of-the-council/operating-at-lloyds/intermediaries/contracts) — Lloyd's
8. [Lloyd's underwriting requirements](https://www.lloyds.com/market-resources/requirements-and-standards/lloyds-requirements-of-the-council/operating-at-lloyds/Underwriting/underwriting) — Lloyd's
9. [Friedland, Estimating Unpaid Claims Using Basic Techniques](https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=60) — Casualty Actuarial Society
10. [Guidewire PolicyCenter: Submissions](https://docs.guidewire.com/cloud/pc/202511/cloudapibf/cloudAPI/topics/122-PCjobTypes/01-submissions/c_submissions.html) — Guidewire, 2025
11. [CAS: Loss Reserving Data Pulled from NAIC Schedule P](https://www.casact.org/publications-research/research/research-resources/loss-reserving-data-pulled-naic-schedule-p) — CAS
