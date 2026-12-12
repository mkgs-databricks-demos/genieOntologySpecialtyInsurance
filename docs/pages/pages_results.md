# UC Pages Results

* Build run: 1030846869071299 (wave 4, session 07), live upsert 2026-12-12T14:15Z UTC
* Call: `pages.upsert_pages(terms, RestPagesClient(ws), domain_id=<pages_domain_id>, dry_run=False, status="DRAFT")` (SDK wheel 0.1.2). `sdk_config.json` has no `pages_status`, so the default `DRAFT` applies.
* Domain: `mkgs_insurance` (`domains/a85c5b1d-d636-496f-86f4-df97cb929cf8`). No domain or subdomain was created; subdomains are proposals only (see `domain_proposal.md`).
* Result: 38 terms, 38 created, 0 updated, 0 unchanged, 0 errors.
* Verification: listing the domain returns 38 pages, all 38 created ids, all `DRAFT`. A second dry run over the same terms reports 38 `unchanged`.
* Known gap: the Data usage section names the source tables (from the term files), not the registered `mv_mkgs_insurance_*` metric views. See the session summary request.

| Term | Action | Page id | Status | Domain / subdomain | Error |
|---|---|---|---|---|---|
| Accident Year | created | `a7fa2005-8372-43d1-b122-8e0effc15b26` | DRAFT | mkgs_insurance / claims (proposed, not created) | none |
| Acquisition Cost Ratio | created | `25cd0b42-5765-4df5-8158-ede7b25b5b3e` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| Age-to-Age Factor | created | `d7818a4e-ba79-41b8-908c-e00ddcb3b981` | DRAFT | mkgs_insurance / claims (proposed, not created) | none |
| Broker | created | `3cb9a4a6-c7d3-491f-a3c6-d6ff38894c79` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| Case Reserve | created | `967dbb21-1570-4c8c-96ad-695c45039b19` | DRAFT | mkgs_insurance / claims (proposed, not created) | none |
| Ceded Premium | created | `424d3c08-2906-4628-8933-de93a27fe0e5` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| Ceded Premium Ratio | created | `dd9155e5-eced-4c7f-b26b-1882bfbf20e9` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| Claim Severity | created | `5c033d47-caaf-4c21-9c84-8ab4b4c38fc1` | DRAFT | mkgs_insurance / claims (proposed, not created) | none |
| Claim Status | created | `6526a6a0-9093-4cee-bf93-867b4b964dfb` | DRAFT | mkgs_insurance / claims (proposed, not created) | none |
| Combined Ratio | created | `f0ede33e-5f96-43cd-b059-4f84e5e27940` | DRAFT | mkgs_insurance / claims (proposed, not created) | none |
| Development Age | created | `83e226bd-9f85-4464-9b1a-71e9b413d088` | DRAFT | mkgs_insurance / claims (proposed, not created) | none |
| Earned Premium | created | `30f18ac5-83a7-42a2-8878-f88d315b00ee` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| Excess of Loss | created | `fa68bffe-91fa-4f27-a8da-1695cc4f1e72` | DRAFT | mkgs_insurance / claims (proposed, not created) | none |
| Expense Ratio | created | `e6c4422b-194e-4c01-b97d-12c114af83e8` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| Exposure Change | created | `1d94dac5-81bf-489c-85c3-6165a98d3843` | DRAFT | mkgs_insurance / renewals (proposed, not created) | none |
| Gross Loss Ratio | created | `8ef55eb1-c54d-4fd6-9579-21509739e4d7` | DRAFT | mkgs_insurance / claims (proposed, not created) | none |
| Gross Written Premium | created | `c6a3b696-1993-4c3d-a966-ed25205477d5` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| Hit Ratio | created | `ecad8f11-5887-462e-a197-42b4c70a5e71` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| IBNR | created | `036fba04-af62-4ea7-bed4-0178f9997d01` | DRAFT | mkgs_insurance / claims (proposed, not created) | none |
| Incurred Loss | created | `72eff257-41dc-44e4-8832-8f8399560390` | DRAFT | mkgs_insurance / claims (proposed, not created) | none |
| Net Earned Premium | created | `4ece9e75-d100-4e2e-94d1-2766eb12e80f` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| Net Loss Ratio | created | `2181a9ba-88cd-4f18-92ae-8760d2699549` | DRAFT | mkgs_insurance / claims (proposed, not created) | none |
| Net Written Premium | created | `19f6864c-ba8f-4eaf-a7f3-94f76ed72faf` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| Paid Loss | created | `71a77614-2550-4ce3-b3d5-63567154dc0b` | DRAFT | mkgs_insurance / claims (proposed, not created) | none |
| Policy Status | created | `50f103d0-543b-4b26-a530-2d4973f3fa2e` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| Quota Share | created | `07b4b772-9c29-4da2-bddd-dad36ad191ed` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| Quote Ratio | created | `e4e81064-fabb-4617-8b3d-2afa6278fb30` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| Reinsurance Recoverable | created | `4f0cfe29-1863-4f95-a486-b2b185378cea` | DRAFT | mkgs_insurance / claims (proposed, not created) | none |
| Renewal Retention | created | `89e50cb3-5051-42f7-8ebc-b10d4b851bd3` | DRAFT | mkgs_insurance / renewals (proposed, not created) | none |
| Renewal Status | created | `594531e2-608c-4c31-b037-550c41152eed` | DRAFT | mkgs_insurance / renewals (proposed, not created) | none |
| Reserve Adequacy | created | `ad8baafc-933d-4b08-af6b-0a9a54c0020e` | DRAFT | mkgs_insurance / claims (proposed, not created) | none |
| Reserve Development | created | `d60fdbb8-9231-4992-abb9-92e276b9446d` | DRAFT | mkgs_insurance / claims (proposed, not created) | none |
| Retention Ratio | created | `fdcf075c-93a7-480b-8d95-2ceb50748df9` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| Risk-Adjusted Rate Change | created | `842d4bf7-8562-4f67-8c55-97079fbbf333` | DRAFT | mkgs_insurance / renewals (proposed, not created) | none |
| Submission | created | `b8655086-cbf3-466f-b1b7-f36ef4baef27` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| Sum Insured | created | `26904743-f259-491f-847f-8ba464db4c78` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| Underwriting Year | created | `6d1f8cb3-5644-41b3-9c9f-3f09497781ac` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |
| Writing Entity | created | `84833793-1490-43e4-b9ec-2849608c238e` | DRAFT | mkgs_insurance / underwriting (proposed, not created) | none |

## Tuning iteration 3 (wave 10, session 14, 2026-12-12)

`upsert_pages` on 3 terms with `domain_id` and `status=DRAFT`; a second dry run reports all 3 `unchanged`.

| Term | Action | Page id | Status | Changed fields | Error |
|---|---|---|---|---|---|
| Gross Loss Ratio | updated | `8ef55eb1-c54d-4fd6-9579-21509739e4d7` | DRAFT | body (unit note) | none |
| Net Loss Ratio | updated | `2181a9ba-88cd-4f18-92ae-8760d2699549` | DRAFT | body (unit note) | none |
| Policies Incepted | created | `2bc0fe05-367e-47b2-8711-93996d57df7d` | DRAFT | new term | none |
