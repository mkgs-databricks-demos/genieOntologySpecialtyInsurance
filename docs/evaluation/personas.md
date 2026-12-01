# Report Simulation Personas — mkgs_insurance

Session 18 (wave 14), build run `491547792738296`. Independent of tuning: written from `docs/semantics/**`, `docs/inputs_report.md` and the source table schemas only. No file under `docs/tuning/` and no agent instructions were read.

Each report is asked as **one Genie conversation** (first turn via `start_conversation_and_wait`, later turns as follow-ups). Ground truth for every turn is in `ground_truth/<report_id>.sql` (one labelled statement per turn) over the source tables in `hls_fde_dev.specialty_insurance`, written and run before the report.

Grading kinds: `scalar` (one number, relative tolerance 1%, a fraction may also appear as a percent), `scalar_any` (either of two accepted readings matches), `top` (the leading label must match), `grouped` (every ground-truth group present with a value within 1%).

## R1 — Underwriting portfolio review (`r1_underwriting_portfolio`)

Persona: head of underwriting preparing the quarterly portfolio pack.

1. What is the total gross written premium across all policies?
2. Break that down by line of business.
3. Which line of business has the highest net written premium?
4. What is the ceded premium ratio for each line of business?
5. How many policies are currently active? (accepted: active rows or distinct active policy ids — the source has repeated `policy_id` values)
6. Who are the top 3 brokers by gross written premium?
7. Show gross written premium by underwriting year (inception year).
8. Which carrier has written the most gross premium?

## R2 — Monthly claims review (`r2_claims_review`)

Persona: claims manager running the monthly claims committee.

1. What is the total incurred loss across all claims?
2. How many claims are currently open?
3. Which loss type has the highest average claim severity?
4. What is the overall paid to incurred ratio?
5. And the IBNR to case reserve ratio?
6. What is the average reporting lag in days between loss date and notification date?
7. How many claims are there in each severity classification?
8. Which adjuster handles the most claims?

## R3 — Renewal pipeline review (`r3_renewal_pipeline`)

Persona: placement broker reviewing the renewal book.

1. What is our renewal retention rate (share of renewals that were bound)?
2. How many renewals were lost to a competitor?
3. Which competing carrier won the most of those lost renewals?
4. What is the premium-weighted average rate change across all renewals?
5. What is the total quoted GWP for bound renewals?
6. How many renewals carry each broker recommendation?
7. What is the premium renewal retention rate (bound quoted GWP over prior GWP)?
8. How many renewals are in each renewal status?

## R4 — Exposure accumulation review (`r4_exposure_accumulation`)

Persona: risk analytics lead checking accumulation.

1. What is the total sum insured across all exposures?
2. Which territory has the largest total sum insured?
3. What is the average risk score by classification society?
4. How many exposures have a risk score of 7 or higher?
5. Which asset type carries the highest total deductible?
6. How many exposure records are there in total?
7. What is total deductible as a share of total sum insured?
8. What is the average sum insured per exposure?
