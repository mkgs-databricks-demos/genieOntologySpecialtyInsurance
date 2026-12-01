# 01 Domain Overview — mkgs_insurance

## Summary
The `mkgs_insurance` domain covers specialty (re)insurance broking analytics for three classes of business: Marine, Aviation and Construction. Its core entities are the policy (premium written, ceded and retained), the claim (paid, case-reserved and IBNR amounts), the renewal (expiring versus quoted premium and rate change) and the exposure (insured asset, sum insured, deductible, territory). The vocabulary and data structures follow London-market conventions as published by Lloyd's (glossaries, coverholder reporting standards, rate-monitoring standards) and US conventions from the NAIC and IRMI glossaries. Stakeholders are underwriters, actuarial and reserving analysts, risk analytics leads and placement brokers.

## Findings

### Premium and reinsurance
* **Gross written premium (GWP)** is the original and additional inward premium before deductions for outward reinsurance ([Lloyd's Blueprint Two, glossary](https://assets.lloyds.com/assets/lloyds-blueprint-two/1/lloyds-blueprint-two.pdf#page=103)).
* **Net written premium (NWP)** is premium written after reinsurance transactions ([III Glossary — P](https://www-legacy.iii.org/resource-center/iii-glossary/P)).
* **Ceded premium** is the premium paid to purchase reinsurance ([NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms)).
* The **cedant / ceding company** is the original insurer that passes (cedes) business to a reinsurer ([IRMI Glossary](https://www.irmi.com/glossary?ancestors=x159873&page=7)). In the source tables `cedant_name` is described as the insured entity; the owner should confirm whether it means the insured or the ceding insurer (see Open questions).

### Market structure
* A **binding authority** is a contract of delegated authority with an approved coverholder; broking facilities and programs are built on such contracts ([Lloyd's — Definitions](https://www.lloyds.com/market-resources/requirements-and-standards/lloyds-requirements-of-the-council/operating-at-lloyds/definitions)).
* The **lead** underwriter is responsible for agreeing terms and overseeing a contract on behalf of following markets ([Lloyd's — Wording expectations for contracts of delegation](https://www.lloyds.com/market-resources/delegated-authorities/market-knowledge/Wording-expectations)).
* Premium is allocated to years of account by the **inception date** of the policy ([Lloyd's syndicate accounts](https://assets.lloyds.com/media-651c0e64-c1d0-4f97-90f7-883c69fe2ef2/e2589d8b-a282-405c-b20a-e47fcd979a37/0510_Accounts_2025Q4_20260220_093951.html)).

### Classes of business
* **Marine hull and machinery** covers physical damage to a ship's hull and machinery; **marine cargo** covers physical damage to cargo in transit by sea and for up to 60 days in storage ([Lloyd's — Marine class of business](https://www.lloyds.com/market-resources/tools/crystal-plus/risk-location-guidance/class-of-business/marine)). Cargo insurance is inland or ocean marine insurance on property in transit ([IRMI — cargo insurance](https://www.irmi.com/term/insurance-definitions/cargo-insurance)).
* **Protection and indemnity (P&I)** is the liability branch of ocean marine insurance ([IRMI — marine insurance](https://www.irmi.com/term/insurance-definitions/marine-insurance); [Swiss Re — Marine risks](https://www.swissre.com/reinsurance/property-and-casualty/marine-risks.html)).
* **Aviation hull** coverage pays for physical damage to aircraft and is written alongside aircraft liability ([IRMI — hull coverage, aircraft](https://www.irmi.com/term/insurance-definitions/hull-coverage-aircraft); [IRMI — aircraft insurance policies](https://www.irmi.com/term/insurance-definitions/aircraft-insurance-policies); [Swiss Re — Aviation risks](https://www.swissre.com/reinsurance/property-and-casualty/aviation-risks.html)).
* **Construction / contractors' all risks (CAR)** covers works under construction against physical hazards; erection all risks (EAR) is the equivalent for plant erection ([Swiss Re — Engineering insurance and reinsurance: an introduction](https://www.swissre.com/dam/jcr%3A3af81051-50db-4ea7-9e07-c0398a9145f9/pub_engineering_insurance_and_reinsurance_en.pdf#page=9); [IRMI — erection all risks insurance](https://www.irmi.com/term/insurance-definitions/erection-all-risks-insurance)). **Delay in start-up (DSU)** covers the loss of revenue from a project's delayed completion after an insured physical loss ([Swiss Re — Delay in start-up insurance](https://www.swissre.com/dam/jcr%3Ab76d1bbf-2d0b-47f1-911a-509232761aaf/pub_delay_in_startup_insurance_en.pdf#page=7)).

### Claims and reserving
* **Incurred losses** are losses sustained in a period, paid or unpaid ([NAIC Glossary](https://content.naic.org/glossary-insurance-terms?id=37)); paid losses plus outstanding (reported, unsettled) losses equal incurred losses ([IRMI Glossary](https://www.irmi.com/glossary?page=195)).
* A **case reserve** is the estimate of the amount for which a particular reported claim will be settled ([IRMI Glossary](https://www.irmi.com/glossary?page=195)).
* **IBNR** (incurred but not reported) covers claims that have occurred but have not been notified to the insurer at the reporting date ([NAIC Glossary](https://content.naic.org/glossary-insurance-terms); [Lloyd's — Glossary and acronyms](https://www.lloyds.com/help/glossary-and-acronyms)).
* **Reporting lag** is the time between the occurrence date of a loss and the date it is first reported ([IRMI — reporting lag](https://www.irmi.com/term/insurance-definitions/reporting-lag)). **Severity** is the size of a loss ([IRMI — severity](https://www.irmi.com/term/insurance-definitions/severity)).

### Exposure and standard data models
* **Sum insured** is a standard field of the Lloyd's coverholder reporting standards (risk, premium and claims data sets) ([Lloyd's Coverholder Reporting Standards v5.2](https://assets.lloyds.com/media-651c0e64-c1d0-4f97-90f7-883c69fe2ef2/b52b8b28-d1dc-42ad-b471-9df868576b56/pdf-reporting-standards-lloyds-coverholder-reporting-standards-user-guide-V52.pdf#page=35)); **deductible** is defined in the [NAIC Glossary](https://content.naic.org/glossary-insurance-terms).
* The Lloyd's coverholder reporting standards are the closest published standard data model for this domain: separate risk (policy/exposure), premium and claims bordereaux keyed by contract and risk reference ([Lloyd's — Reporting standards](https://www.lloyds.com/market-resources/delegated-authorities/market-knowledge/reporting-standards)).

## Relevance to the source tables
| Finding | Table / column | How it is used (measure, dimension, filter, page) |
|---|---|---|
| GWP, NWP, ceded premium | `hls_fde_dev.specialty_insurance.policies` `gwp`, `nwp`, `ceded_premium` | measures; glossary pages |
| Class of business (Marine, Aviation, Construction) and sub-lines | `policies` `line_of_business`, `sub_line` | dimensions; coded values confirmed by EDA |
| Inception / expiry | `policies` `inception_date`, `expiry_date` | time dimensions (underwriting year) |
| Cedant, facility, lead underwriter, broker, carrier | `policies` `cedant_name`, `facility_name`, `underwriter_name`, `broker_name`, `carrier_name` | dimensions |
| Incurred = paid + case reserve; IBNR | `hls_fde_dev.specialty_insurance.claims` `incurred_amount`, `paid_amount`, `reserve_amount`, `ibnr_estimate` | measures |
| Loss date / notification date | `claims` `loss_date`, `notification_date` | reporting lag measure; time dimensions |
| Claim status, severity class, loss type | `claims` `claim_status`, `severity`, `loss_type` | dimensions / filters (coded) |
| Renewal pricing | `hls_fde_dev.specialty_insurance.renewals` `prior_gwp`, `quoted_gwp`, `rate_change_pct`, `exposure_change_pct` | measures |
| Sum insured, deductible, territory, risk score | `hls_fde_dev.specialty_insurance.exposures` | measures and dimensions |

## Open questions
* Does `policies.cedant_name` hold the insured or the ceding insurer? The column comment says "insured entity (cedant)".
* Is `policies.gwp` the 100% (whole-risk) premium or the carrier's line share?
* Are all amounts already converted to USD (`currency` holds the original code)?
* No earned premium or expense columns exist; loss and combined ratios need a proxy or are not computable (see `02`).

## Sources
1. [Lloyd's Blueprint Two — Glossary of terms](https://assets.lloyds.com/assets/lloyds-blueprint-two/1/lloyds-blueprint-two.pdf#page=103) — Lloyd's
2. [III Glossary — P](https://www-legacy.iii.org/resource-center/iii-glossary/P) — Insurance Information Institute
3. [Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms) — NAIC
4. [IRMI Glossary](https://www.irmi.com/glossary?ancestors=x159873&page=7) — IRMI
5. [Definitions](https://www.lloyds.com/market-resources/requirements-and-standards/lloyds-requirements-of-the-council/operating-at-lloyds/definitions) — Lloyd's
6. [Wording expectations for contracts of delegation](https://www.lloyds.com/market-resources/delegated-authorities/market-knowledge/Wording-expectations) — Lloyd's
7. [Marine — class of business guidance](https://www.lloyds.com/market-resources/tools/crystal-plus/risk-location-guidance/class-of-business/marine) — Lloyd's
8. [Marine risks](https://www.swissre.com/reinsurance/property-and-casualty/marine-risks.html) — Swiss Re
9. [Aviation risks](https://www.swissre.com/reinsurance/property-and-casualty/aviation-risks.html) — Swiss Re
10. [Engineering insurance and reinsurance — an introduction](https://www.swissre.com/dam/jcr%3A3af81051-50db-4ea7-9e07-c0398a9145f9/pub_engineering_insurance_and_reinsurance_en.pdf#page=9) — Swiss Re
11. [Delay in start-up insurance](https://www.swissre.com/dam/jcr%3Ab76d1bbf-2d0b-47f1-911a-509232761aaf/pub_delay_in_startup_insurance_en.pdf#page=7) — Swiss Re
12. [IRMI — reporting lag](https://www.irmi.com/term/insurance-definitions/reporting-lag) — IRMI
13. [IRMI — severity](https://www.irmi.com/term/insurance-definitions/severity) — IRMI
14. [Glossary and acronyms](https://www.lloyds.com/help/glossary-and-acronyms) — Lloyd's
15. [Lloyd's Coverholder Reporting Standards v5.2](https://assets.lloyds.com/media-651c0e64-c1d0-4f97-90f7-883c69fe2ef2/b52b8b28-d1dc-42ad-b471-9df868576b56/pdf-reporting-standards-lloyds-coverholder-reporting-standards-user-guide-V52.pdf#page=35) — Lloyd's
16. [Reporting standards](https://www.lloyds.com/market-resources/delegated-authorities/market-knowledge/reporting-standards) — Lloyd's
