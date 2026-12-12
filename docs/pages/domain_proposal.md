# Discover Domain / Subdomain Proposal

Status: **proposal only. Nothing was created** (design decision 2: creating domains is opt-in, and this session's authorizations cover pages only).

* Parent domain (exists, owner-controlled): `mkgs_insurance` (`sdk_config.json` `pages_domain_id`). All 38 pages live directly in it.
* Source: `docs/research/05_domain_subdomain_proposal.md` (session 02).

| Proposed subdomain | Source tables | Terms |
|---|---|---|
| `underwriting` | policies, submissions, exposures | 18 |
| `claims` | claims, claim_valuations | 16 |
| `renewals` | renewals | 4 |

If the owner approves creating the subdomains, a rerun of session 07 cannot move pages by itself: `upsert_pages` matches titles inside one domain and never changes a page's domain. Moving pages would need a separate, approved step.
