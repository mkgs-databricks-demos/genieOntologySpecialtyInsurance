# genieOntologySpecialtyInsurance

A generic specialty insurance Genie Ontology demo built with the [Genie Ontology Modeled Knowledge SDK](https://github.com/mkgs-databricks-demos/genie-ontology-modeled-knowledge-sdk). It models **one specialty carrier's own book** across **Marine**, **Aviation** and **Construction**, seen from the **carrier's underwriting team**, with synthetic data. It is designed to be reusable for any specialty or commercial insurance carrier engagement.

**Perspective:** the book is written through the group's own fictional writing entities (`Company Syndicate 1234`, `Company Europe SE`, `Company Insurance UK Ltd`, `Company Specialty Inc`). Brokers are the distribution channel that submits and places business. Real market names appear only as renewal competitors. The personas are underwriters, class and portfolio managers, pricing and reserving actuaries, claims managers, the outwards reinsurance team and underwriting leadership. Investment income and the operating ratio are out of scope; they sit with finance, not underwriting.

## Architecture

| Component | Purpose | Path |
|---|---|---|
| **Synthetic data** | Creates the schema and populates six source tables | `notebooks/generate_synthetic_data` |
| **Metric views** | SDK-generated Declarative Automation Bundle that registers the metric views | `ontology-metric-views/` (scaffolded by the SDK) |
| **Genie Agents** | SDK-generated Declarative Automation Bundle that deploys the Genie Agent | `ontology-genie-agents/` (scaffolded by the SDK) |

## Source Tables

All dates are relative to the generator's as-of date (see Step 2).

| Table | Grain | Key Columns |
|---|---|---|
| `policies` | one row per policy | `writing_entity`, `underwriting_year`, `line_of_business`, `sub_line`, `gwp`, `nwp`, `ceded_premium`, `retention_ratio`, `earned_premium`, `brokerage_commission`, `other_uw_expenses`, `broker_name`, `underwriter_name`, `policy_status` |
| `submissions` | one row per broker submission | `submission_status` (Received, Quoted, Bound, Declined, Not Taken Up), `submission_type`, `broker_name`, `quoted_gwp`, `policy_id` (set only when Bound; every policy has exactly one Bound submission) |
| `claims` | one row per claim, as of the as-of date | `accident_year`, `underwriting_year`, `claim_status`, `incurred_amount` (= paid + reserve), `paid_amount`, `reserve_amount`, `ibnr_estimate`, `ri_recoverable`, `net_incurred`, `loss_type`, `adjuster_name`, `severity` |
| `claim_valuations` | one row per claim per quarter-end, plus the as-of date | `valuation_date`, `accident_year`, `underwriting_year`, `development_months`, `paid_to_date`, `case_reserve`, `ibnr_estimate`, `incurred_to_date`, `ri_recoverable_to_date`, `net_incurred_to_date`. The latest row equals the `claims` row |
| `renewals` | one row per renewal (expired, or expiring within 90 days) | `renewal_status`, `rate_change_pct`, `exposure_change_pct`, `quoted_gwp`, `loss_ratio_prior_3yr`, `competing_carrier`, `broker_recommendation` |
| `exposures` | one row per insured asset | `sum_insured`, `deductible`, `risk_score`, `asset_type`, `territory`, `classification` |

Every fact table joins to `policies` on `policy_id` (many-to-one), and `claim_valuations` joins to `claims` on `claim_id`.

## Target Metrics

The data supports metric views for:
- **Gross and Net Written Premium (GWP, NWP)** and **Ceded Premium Ratio** (ceded / GWP)
- **Earned Premium** and **gross and net Loss Ratio on an earned basis** (incurred or net incurred / earned premium)
- **Expense Ratio** ((brokerage + other underwriting expenses) / earned premium) and **Combined Ratio** (loss ratio + expense ratio)
- **Reserve Adequacy and development**: incurred and paid triangles by accident year or underwriting year (year of account), age-to-age factors, favorable or adverse development between valuations
- **Quote Ratio and Hit Ratio** by broker and class (bound / submissions)
- **Risk-adjusted Rate Change**, exposure change and **Renewal Retention Rate** (bound renewals / decided renewals)

---

## Deploying This Yourself

### What You Need

1. **A Databricks workspace** with serverless compute (jobs and notebooks), a SQL warehouse, and Genie (Genie Agents) enabled.
2. **The Genie Ontology Modeled Knowledge SDK** cloned into your workspace. Clone the repo into a Workspace Git folder:
   ```
   /Workspace/Users/<you>/genie-ontology-modeled-knowledge-sdk
   ```
   The SDK README has the full setup instructions. You need the SDK deployed as a bundle with its wheel published and its six skills published before you can run a project.
3. **A Unity Catalog catalog** where you can create schemas and views. The default in this repo is `hls_fde_dev`; you will change this to your own catalog.
4. **Databricks CLI** with Declarative Automation Bundles support (v1.27.0+).
5. **A [genie-build-waves](https://github.com/mkgs-databricks-demos/genie-build-waves) checkout** in your workspace, to deploy a build instance for the run.

### Step-by-Step

#### Step 0: Set Up the SDK (once per workspace)

If you haven't already, deploy the SDK bundle and publish its wheel and skills. From the SDK folder:

1. Open `notebooks/setup_sdk` on serverless. Fill the widgets:
   - `sdk_catalog`: an existing catalog for the SDK schema
   - `sdk_schema`: a new schema name (default `ontology_sdk`)
   - `warehouse_id`: your SQL warehouse ID
   - `readers`: optional principals who need access
2. From a terminal at the SDK root:
   ```bash
   databricks bundle validate --strict -t dev
   databricks bundle deploy -t dev
   databricks bundle run sdk_smoke -t dev
   ```
3. Publish the six skills:
   ```bash
   # Run notebooks/publish_skills on serverless
   ```
4. Note the resolved SDK schema and `sdk_wheels` volume path from `databricks bundle summary -t dev`.

#### Step 1: Clone This Repo and Edit `sdk_config.json`

Clone this repo into your workspace:
```
/Workspace/Users/<you>/genieOntologySpecialtyInsurance
```

Edit `sdk_config.json`. The checked-in file holds demo defaults (`hls_fde_dev`, `specialty_insurance`, domain `mkgs_insurance`); change these to match your environment:

* `target_catalog` and the catalog in each `source_tables` entry: `<YOUR_CATALOG>`
* `target_schema` and the schema in each `source_tables` entry, if you don't use `specialty_insurance`
* `domain_name`: `<YOUR_DOMAIN>`, the name of your Discover domain (the demo uses `mkgs_insurance`)
* Keep `domain_context`, the six `source_tables`, `max_metric_views_per_agent: 30` and `sdk_distribution: "wheel"` unless you change the data.

Workspace-specific values (`warehouse_id`, `pages_domain_id`, `skills`) are not checked in; you add them after Step 3.

#### Step 2: Generate the Synthetic Data

**Prerequisites:**
* A governed tag (the demo uses `mkgs_insurance`) whose allowed values include `<line>_policies`, `<line>_submissions`, `<line>_claims`, `<line>_claim_valuations`, `<line>_renewals` and `<line>_exposures`, plus `<line>_agent` for the Genie Agent. With the default line `specialty` that is 7 values, e.g. `specialty_policies`. The tag cell fails if a value is not allowed.
* A Discover domain named `<YOUR_DOMAIN>` if you want UC Pages published (Step 3).

Open `notebooks/generate_synthetic_data` on serverless and set the notebook parameters (no find-and-replace is needed):

| Parameter | Default | Meaning |
|---|---|---|
| `catalog_use` | `hls_fde_dev` | Target catalog |
| `schema_use` | `specialty_insurance` | Target schema (created if missing) |
| `domain_tag_key` | `mkgs_insurance` | Governed tag key applied to every table |
| `domain_tag_line` | `specialty` | Tag value prefix: tables get `<line>_<table>` |
| `as_of_date` | blank | The date the book is observed. **Blank means the day before the run date.** Pass a `yyyy-MM-dd` date to reproduce a data set exactly |

Run all cells. The `Validate keys and relationships` cell fails the run on duplicate keys, orphan rows or a broken submission-to-policy link. Check the row counts in the last cell (with the defaults: about 2,500 policies, 8,750 submissions, 2,950 claims, 22,000 claim valuations, 1,350 renewals and 3,500 exposures).

The as-of date anchors the data: inceptions fall in the 4 years ending on it, and policy, claim, renewal and submission status, earned premium and the valuation dates are computed as of it. Randomness is seeded, so the same parameters on the same query plan give the same data.

**Regenerating later:** the notebook replaces the tables. Afterwards, run `REFRESH MATERIALIZED VIEW` on any materialized metric views, or they keep serving the old data.

#### Step 3: Scaffold the Project with the SDK Init Notebook

**Important:** Run the init notebook from a copy outside both the SDK and this repo.

1. Copy the SDK's `notebooks/init_ontology_project` to a scratch location (e.g., `/Workspace/Users/<you>/scratch/init_ontology_project`).
2. Open it on serverless and fill the widgets:

| Widget | Value |
|---|---|
| `domain_name` | `<YOUR_DOMAIN>` (must match the Discover domain name) |
| `domain_context` | (paste from `sdk_config.json`) |
| `target_catalog` | `<YOUR_CATALOG>` |
| `target_schema` | `specialty_insurance` |
| `source_tables` | the six tables, comma-separated: `<YOUR_CATALOG>.specialty_insurance.policies,...submissions,...claims,...claim_valuations,...renewals,...exposures` |
| `warehouse_id` | your SQL warehouse ID |
| `sdk_volume_path` | (from SDK bundle summary, e.g., `/Volumes/<catalog>/ontology_sdk/sdk_wheels`) |
| `sdk_version` | (the installed SDK version, e.g., `0.1.2`) |
| `skills_catalog` | (the SDK catalog) |
| `skills_schema` | (the SDK schema, e.g., `ontology_sdk`) |
| `target_dir` | `/Workspace/Users/<you>/genieOntologySpecialtyInsurance` |
| `branch` | `genie-build-specialty-insurance` (or your feature branch name) |
| `max_metric_views_per_agent` | `30` |

3. Run the notebook top to bottom. It will:
   - Validate the config and check access to source tables
   - Check prerequisites (SDK wheel, skills, warehouse, Git folder)
   - Scaffold `ontology-metric-views/` and `ontology-genie-agents/` into this repo
   - Write the gitignored `variable-overrides.json` files for both bundles
   - Print the exact deploy and run commands

   The SDK may warn that it is not running from a Git folder; that warning is harmless when this repo is a Git folder.

4. After scaffolding, add the workspace-specific keys to `sdk_config.json` by hand. Rerunning init with force overwrites `sdk_config.json` and drops them, so add them again after any forced rerun:
   ```json
   "warehouse_id": "<WAREHOUSE_ID>",
   "pages_domain_id": "<DISCOVER_DOMAIN_ID>",
   "skills": {
     "catalog": "<SDK_CATALOG>",
     "schema": "<SDK_SCHEMA>",
     "ids": [
       "ontology_domain_research",
       "ontology_context_extraction",
       "ontology_deep_eda",
       "ontology_mv_synthesis",
       "ontology_agent_curation",
       "ontology_tuning"
     ]
   }
   ```

5. Validate the metric-views bundle:
   ```bash
   cd <project>/ontology-metric-views
   databricks bundle validate --strict --target dev
   ```

#### Step 4: Deploy genie-build-waves and Run the Build

1. Deploy a genie-build-waves instance for this project. The guided notebook prints the exact commands. Key settings:
   - `build_root` = this project's workspace path
   - `manifest_path` = `<build_root>/docs/plans/waves.json`
   - `branch` = your feature branch

2. Run setup and check that `validate_manifest` reports 0 errors.

3. Start the build job. The build runs 15 waves (0–14):
   - **Wave 0:** Inputs check
   - **Wave 1:** Discovery (domain research, context extraction and EDA in parallel)
   - **Wave 2:** Metric view synthesis
   - **Wave 3:** Metric view registration
   - **Wave 4:** UC Pages and Genie Agent curation
   - **Wave 5:** Genie Agent deployment
   - **Wave 6:** Benchmark authoring
   - **Wave 7:** Benchmark baseline
   - **Waves 8–10:** Tuning iterations 1–3 (mandatory, metric views first)
   - **Waves 11–13:** Tuning iterations 4–6 (conditional, until accuracy stops improving)
   - **Wave 14:** Independent report simulation

4. Monitor the build. Each wave has a gate that must pass before the next wave starts. Owner actions may be needed if:
   - A session is blocked (check the status file and repair from the integrate task)
   - Tuning is exhausted (accept the accuracy curve or add iterations)

#### Step 5: Verify the Outputs

After the build completes:
- Metric views are registered in `<YOUR_CATALOG>.specialty_insurance`
- A Genie Agent is deployed and answerable
- Benchmark accuracy is recorded in `docs/tuning/`
- UC Pages (if a Discover domain was set) are published

Test the Genie Agent with questions like:
- "What is the earned loss ratio, gross and net, by line of business for the latest underwriting year?"
- "What is our combined ratio by writing entity?"
- "Show the incurred development triangle for Marine by accident year."
- "Which brokers have the highest hit ratio on new business?"
- "Which renewals are we losing to competitors, and to whom?"

---

## Using Genie Code

If you prefer to run the build interactively with Genie Code instead of the autonomous build-waves pipeline, you can use the SDK's six Genie Code skills directly. Start a Genie Code session in this repo and prompt:

> "I have a specialty insurance project at `<path to this repo>`. The `sdk_config.json` is ready and the source tables are populated. Walk me through the Rapid Ontology Standup using the SDK skills: domain research, context extraction, deep EDA, metric view synthesis, agent curation, and tuning."

Genie Code will load the SDK skills and guide you through each stage interactively, with you reviewing and approving at each gate.

---

## Customizing for Your Domain

This repo uses specialty insurance as the example domain, but the pattern is generic. To adapt it for a different domain:

1. **Replace the synthetic data notebook** with one that creates tables for your domain (e.g., healthcare claims, supply chain, financial services).
2. **Edit `sdk_config.json`** — change `domain_name`, `domain_context`, and `source_tables` to match your data.
3. **Run the SDK** — it will autonomously research your domain, synthesize appropriate metric views, and curate a Genie Agent tuned to your data.

The SDK handles the domain-specific work. You provide the data and the business context; it produces the ontology.

## Known Issues

From the first build on this repo (older data model), for the next build to address:
* `Open Claim Count` counted every non-closed claim rather than `claim_status = 'Open'`; define open-claim measures explicitly.
* The claims metric view had no adjuster dimension (`adjuster_name` exists in `claims`).
* Benchmark questions with defects capped tuning accuracy; re-baseline them after a build, and label any rescore as offline.
* Year-filter comments added during late tuning were net-negative; keep metric view comments narrow.

## License

See [LICENSE](LICENSE).
