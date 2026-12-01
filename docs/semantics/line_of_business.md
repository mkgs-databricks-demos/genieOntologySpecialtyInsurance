---
term: Line of Business
synonyms: [class of business, LOB, specialty line, sub line]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Gross Written Premium, Loss Ratio]
sources: ['https://www.lloyds.com/market-resources/tools/crystal-plus/risk-location-guidance/class-of-business/marine', 'https://www.swissre.com/reinsurance/property-and-casualty/aviation-risks.html', 'https://www.swissre.com/dam/jcr%3A3af81051-50db-4ea7-9e07-c0398a9145f9/pub_engineering_insurance_and_reinsurance_en.pdf#page=9']
---
## Definition

The class of insurance: here Marine (hull, cargo, liabilities), Aviation (hull and liability) and Construction (contractors' / erection all risks) ([Lloyd's Marine class](https://www.lloyds.com/market-resources/tools/crystal-plus/risk-location-guidance/class-of-business/marine); [Swiss Re Aviation](https://www.swissre.com/reinsurance/property-and-casualty/aviation-risks.html); [Swiss Re Engineering](https://www.swissre.com/dam/jcr%3A3af81051-50db-4ea7-9e07-c0398a9145f9/pub_engineering_insurance_and_reinsurance_en.pdf#page=9)).

## Business context

The primary reporting dimension for every specialty KPI and for regulatory line reporting.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

line_of_business and sub_line (dimensions).

## Values from EDA

values_from_eda: true

Columns: line_of_business, sub_line. Code meanings are confirmed from the deep EDA profiles (`## Coded values`) before publishing.
