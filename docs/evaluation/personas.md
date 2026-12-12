# Report Personas — mkgs_insurance (wave 14, session 18)

Independent report simulation. Personas and turns were written from `docs/research/02_kpi_definitions.md`, `docs/data_profiles/**`, `docs/inputs_report.md` and the source-table schemas only. No file under `docs/tuning/` and no agent instructions were read.

Each report is asked as one Genie conversation (first turn starts it, the rest are follow-ups). Ground truth for every turn is pre-registered in `docs/evaluation/ground_truth/<report>.sql` (one block per turn, marked `-- @turn Rn-Tnn`) over the source tables in `hls_fde_dev.specialty_insurance`, not the metric views.

KPI conventions (from `docs/research/02_kpi_definitions.md`): ratios are ratio of sums; loss and expense ratios are on an earned basis; claims and earned premium are aggregated separately before dividing (no fan-out); renewal retention excludes `Quoted`.

## R1 — Head of Portfolio Management: premium review
A portfolio manager preparing a quarterly premium pack for the executive committee.

| Turn | Question |
|---|---|
| R1-T01 | What is our total gross written premium by line of business? |
| R1-T02 | For Marine, break GWP down by underwriting year. |
| R1-T03 | What are Marine's net written premium and retention ratio (NWP divided by GWP) by underwriting year? |
| R1-T04 | Which writing entity wrote the most Marine GWP in underwriting year 2025, and how much? |
| R1-T05 | Across all lines, what is the ceded premium ratio (ceded premium divided by GWP) by line of business? |
| R1-T06 | What is earned premium by line of business for underwriting year 2025? |
| R1-T07 | Who are the top 3 brokers by GWP across all lines? |
| R1-T08 | How many policies are Active, Expired and Cancelled in each line of business? |

## R2 — Chief Underwriting Officer: profitability
A CUO reviewing technical profitability by line ahead of business planning.

| Turn | Question |
|---|---|
| R2-T01 | What is the gross loss ratio (incurred losses over earned premium) by line of business? |
| R2-T02 | Now show the gross loss ratio by underwriting year across all lines. |
| R2-T03 | What is the expense ratio, brokerage plus other underwriting expenses over earned premium, by line of business? |
| R2-T04 | What is the combined ratio (gross loss ratio plus expense ratio) by line of business? |
| R2-T05 | What is the net loss ratio by line, using net incurred over net earned premium (earned premium times retention ratio)? |
| R2-T06 | Which loss type has the highest total incurred amount, and how much is it? |
| R2-T07 | How many claims are currently Open or Reopened in each line of business? |
| R2-T08 | List the top 5 claims by incurred amount with their line of business and loss type. |

## R3 — Distribution Manager: submissions funnel and renewals
A distribution lead reviewing broker flow, conversion and renewal retention.

| Turn | Question |
|---|---|
| R3-T01 | How many submissions did we receive in 2025 by line of business? |
| R3-T02 | What was the quote ratio (submissions quoted over submissions received) by line for submissions received in 2025? |
| R3-T03 | And the hit ratio (bound over quoted) by line for those 2025 submissions? |
| R3-T04 | Which underwriter has the highest hit ratio across all submissions? |
| R3-T05 | How many renewals are in each renewal status? |
| R3-T06 | What is the renewal retention rate by policy count, Bound over Bound plus Declined plus Lost to Competitor, by line of business? |
| R3-T07 | What is the prior-premium-weighted average rate change across all renewals by line of business? |
| R3-T08 | Which competing carrier has won the most renewals from us, and how many? |

## R4 — Reserving Actuary and Exposure Manager: claims development and exposure
A reserving actuary checking development, plus an exposure manager on accumulation.

| Turn | Question |
|---|---|
| R4-T01 | What are current total paid, case reserve and IBNR by accident year? |
| R4-T02 | What is the paid-to-incurred ratio by accident year? |
| R4-T03 | For accident year 2023, what is cumulative incurred to date at 12, 24 and 36 months of development? |
| R4-T04 | What is the 12-to-24 month incurred age-to-age factor by accident year? |
| R4-T05 | What is total sum insured by asset type for Marine policies? |
| R4-T06 | Which territory has the highest total sum insured across all exposures? |
| R4-T07 | What is the average exposure risk score by line of business? |
| R4-T08 | How many claims are Catastrophic severity, and what is their total net incurred? |

## Grading rule (pre-registered)
* Graded values are the ground-truth columns named `m_*`; other columns are dimensions.
* A turn is `correct` when every graded value of the ground truth appears in the Genie query result within 0.5% relative tolerance (ratios also accepted as percentages, x100), `partial` when at least half do, otherwise `incorrect`. A turn with no query attachment or a failed query is `incorrect`.
* Score: correct = 1, partial = 0.5, incorrect = 0. Report score = mean over its turns; overall = mean over all turns. Target 80% (recorded, not gated).
