---
term: Reporting Lag
synonyms: [notification lag, report lag, reporting delay]
domain: mkgs_insurance
subdomain: claims
related_terms: [IBNR, Incurred Loss]
sources: ['https://www.irmi.com/term/insurance-definitions/reporting-lag']
---
## Definition

The time between the date a loss occurs and the date it is first reported ([IRMI - reporting lag](https://www.irmi.com/term/insurance-definitions/reporting-lag)).

## Business context

Longer lags mean more IBNR; used by reserving and claims teams.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims

avg(datediff(notification_date, loss_date)) in days, per claim.
