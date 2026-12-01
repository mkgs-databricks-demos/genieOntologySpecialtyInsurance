# Discover Domain Proposal — mkgs_insurance

Session 07 did not create any domain or subdomain (design decision 2: opt-in; not approved for this session).

* Domain in use: the existing Discover domain `mkgs_insurance` set in `sdk_config.json` `pages_domain_id` (owner-controlled, draft). All 39 pages were created there.
* Proposed subdomains (from `docs/research/05_domain_subdomain_proposal.md`), for the owner to create if wanted:

| subdomain | description | page count |
|---|---|---|
| underwriting | Premium written, ceded and retained, insured exposure and written-basis loss performance | 17 |
| claims | Claim counts, paid, case reserves, IBNR, severity, frequency and reporting lag | 14 |
| renewals | Renewal pipeline: retention, rate change, premium and exposure change, broker recommendations | 8 |

If subdomains are created later, re-run session 07 with the subdomain ids; the upsert is idempotent and only updates pages in the target domain.
