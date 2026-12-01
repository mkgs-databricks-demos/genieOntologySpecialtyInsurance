# UC Pages Results — mkgs_insurance

Session 07 (wave 4), build run `491547792738296`, 2026-12-01. Live `upsert_pages(..., domain_id=<pages_domain_id>, dry_run=False, status="DRAFT")` with the installed SDK wheel 0.1.2. `sdk_config.json` has no `pages_status`, so pages are `DRAFT`.

* Domain: `mkgs_insurance` (`sdk_config.json` `pages_domain_id`). No domain or subdomain was created; subdomain below is the term's front-matter `subdomain` (see `domain_proposal.md`).
* Result: 39 created, 0 updated, 0 unchanged, 0 errors.
* Verification: listing the domain's pages afterwards returned 39 pages, all 39 ids below, all `DRAFT`, all in the target domain. A second dry run reported 39 `unchanged` (idempotent).
* Data usage: all 39 page bodies have a `## Data usage` section copied from `docs/semantics/`. It names the source tables and the calculation, but none of the 39 bodies names a registered metric view (`mv_mkgs_insurance_*`, see `docs/registration/registration_results.md`). The SDK upsert does not add asset links, and this session does not edit glossary files. A gap to fix later: add the metric view names to the glossary `## Data usage` sections (session 02's files) and re-run this session, or link the views to the pages as `RELATED_ASSETS`.

| term | action | page id | status | domain / subdomain | error |
|---|---|---|---|---|---|
| Broker Recommendation | created | `b99305c3-206a-406b-b9ce-0f6a471d0ef6` | DRAFT | mkgs_insurance / renewals | none |
| Broking Facility | created | `f619cd2e-8e48-4593-acac-0c9c0bd55829` | DRAFT | mkgs_insurance / underwriting | none |
| Case Reserve | created | `77ac82f1-f49f-441f-aef8-76d60478ac6a` | DRAFT | mkgs_insurance / claims | none |
| Cedant | created | `794db64f-710f-46e8-99af-ba6703798e4d` | DRAFT | mkgs_insurance / underwriting | none |
| Ceded Premium | created | `283ad3cd-9d54-40d4-afdc-059f04781e05` | DRAFT | mkgs_insurance / underwriting | none |
| Ceded Premium Ratio | created | `6c851306-a9a3-4227-98d2-e6d8ba029039` | DRAFT | mkgs_insurance / underwriting | none |
| Claim Frequency | created | `3ae51d36-1f6c-4b10-8350-7efd9e92abf2` | DRAFT | mkgs_insurance / claims | none |
| Claim Severity | created | `5077d809-7219-4e25-b604-b67968252b1f` | DRAFT | mkgs_insurance / claims | none |
| Claim Status | created | `25b7c532-14a3-4706-a12f-e4828abed2e7` | DRAFT | mkgs_insurance / claims | none |
| Combined Ratio | created | `b3ae06fb-c8d2-46ae-8260-0d9e2dd9a357` | DRAFT | mkgs_insurance / underwriting | none |
| Deductible | created | `06e27e8d-6da0-481f-bc33-30240e1a25a9` | DRAFT | mkgs_insurance / underwriting | none |
| Expense Ratio | created | `98accdb0-29a6-4d98-8343-a11c58c59045` | DRAFT | mkgs_insurance / underwriting | none |
| Exposure | created | `2936ab34-97eb-432f-83b7-65dcd15daefc` | DRAFT | mkgs_insurance / underwriting | none |
| Exposure Change | created | `437819d6-8aea-4866-9171-2589c282d7c1` | DRAFT | mkgs_insurance / renewals | none |
| Gross Premium Change at Renewal | created | `f01e012b-b189-4c9a-a7cf-731011826ba2` | DRAFT | mkgs_insurance / renewals | none |
| Gross Written Premium | created | `959af2fb-cc36-4ec2-936c-a933fc4903f0` | DRAFT | mkgs_insurance / underwriting | none |
| IBNR | created | `599ae264-85df-4d41-9ad9-f5a66c5c0748` | DRAFT | mkgs_insurance / claims | none |
| IBNR to Case Reserve Ratio | created | `8a8aaead-d30a-46e9-92ae-d99abe28bccb` | DRAFT | mkgs_insurance / claims | none |
| Incurred Loss | created | `b1f0b153-130a-4264-b271-f0afe4e399ac` | DRAFT | mkgs_insurance / claims | none |
| Line of Business | created | `4dede62d-df0f-41e3-9a02-2c23d2ceb1f6` | DRAFT | mkgs_insurance / underwriting | none |
| Loss Ratio | created | `7cb083e5-84cc-4c31-be56-c3cf386bd985` | DRAFT | mkgs_insurance / underwriting | none |
| Loss Type | created | `0efd5026-597a-4206-9faf-c093c0940664` | DRAFT | mkgs_insurance / claims | none |
| Net Written Premium | created | `9a72cb6c-d4a6-4655-ae94-e4dc77d8cd4a` | DRAFT | mkgs_insurance / underwriting | none |
| Paid Loss | created | `1e2cdd07-2b70-4668-871c-5d2e2797fed4` | DRAFT | mkgs_insurance / claims | none |
| Paid to Incurred Ratio | created | `d8199803-7ac5-453c-a40b-66f4ca2a75b2` | DRAFT | mkgs_insurance / claims | none |
| Policy Status | created | `1580a5be-b1e6-484b-8a21-2c8a22939bf0` | DRAFT | mkgs_insurance / underwriting | none |
| Premium Renewal Retention Rate | created | `2d51ae45-5072-45a4-97a9-8d2046feccbc` | DRAFT | mkgs_insurance / renewals | none |
| Premium to Sum Insured Rate | created | `339ece24-eff8-48af-8321-bacb25c2e836` | DRAFT | mkgs_insurance / underwriting | none |
| Prior Three Year Loss Ratio | created | `419cbd43-183b-46c4-8a49-bfd2254a644a` | DRAFT | mkgs_insurance / renewals | none |
| Renewal Retention Rate | created | `32eeaf3c-79f8-40f1-8f7c-7b9f9ad61779` | DRAFT | mkgs_insurance / renewals | none |
| Renewal Status | created | `e1c0690a-ce28-4d5e-9aec-5e776c93fcff` | DRAFT | mkgs_insurance / renewals | none |
| Reporting Lag | created | `28f22a75-4f15-4430-9f60-5bb27809498a` | DRAFT | mkgs_insurance / claims | none |
| Reserve Adequacy | created | `ceaeaca9-809d-4d2b-b55f-7209a7aef6ee` | DRAFT | mkgs_insurance / claims | none |
| Retention Ratio | created | `105a142a-8d11-4336-8f9f-3496b78f41c9` | DRAFT | mkgs_insurance / underwriting | none |
| Risk Adjusted Rate Change | created | `adb9e807-98bc-475f-8d2e-92ea40625f0d` | DRAFT | mkgs_insurance / renewals | none |
| Risk Score | created | `d3cd9dc6-5eb7-48c6-a9e0-4e9ba2aa1402` | DRAFT | mkgs_insurance / underwriting | none |
| Severity Classification | created | `c5acba0e-f891-4574-b89f-2033947d5e48` | DRAFT | mkgs_insurance / claims | none |
| Sum Insured | created | `cd8749ae-3991-4011-91dd-47c1c3adfb93` | DRAFT | mkgs_insurance / underwriting | none |
| Ultimate Loss | created | `fbfdfac4-0c4a-4dd3-b9b8-1d58fc2521e3` | DRAFT | mkgs_insurance / claims | none |
