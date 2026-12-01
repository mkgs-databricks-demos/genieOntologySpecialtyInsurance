# genieOntologySpecialtyInsurance

A generic, carrier-neutral specialty insurance Genie Ontology demo built with the [Genie Ontology Modeled Knowledge SDK](https://github.com/mkgs-databricks-demos/genie-ontology-modeled-knowledge-sdk). Covers **Marine**, **Aviation**, and **Construction** lines of business with synthetic data. Designed to be reusable for any specialty or commercial insurance customer engagement.

## Architecture

Three Databricks Asset Bundles:

| Bundle | Purpose | Path |
|---|---|---|
| **0 — Synthetic Data** | Creates schema and populates four source tables with synthetic specialty insurance data | `notebooks/generate_synthetic_data` |
| **1 — Metric Views** | SDK-generated metric view registration (loss ratio, GWP, NWP, combined ratio, reserve adequacy, ceded premium ratio) | `ontology-metric-views/` |
| **2 — Genie Agents** | SDK-generated Genie Agent deployment for specialty insurance analytics | `ontology-genie-agents/` |

## Source Tables

| Table | Description | Key Columns |
|---|---|---|
| `policies` | Specialty insurance policies across Marine, Aviation, Construction | `gwp`, `nwp`, `ceded_premium`, `retention_ratio`, `line_of_business`, `sub_line` |
| `claims` | Claims against policies with paid, reserved, and IBNR amounts | `incurred_amount`, `paid_amount`, `reserve_amount`, `ibnr_estimate`, `loss_type`, `severity` |
| `renewals` | Renewal pipeline with rate changes, loss history, competitive dynamics | `rate_change_pct`, `loss_ratio_prior_3yr`, `renewal_status`, `broker_recommendation` |
| `exposures` | Asset-level exposure detail (vessels, aircraft, construction projects) | `sum_insured`, `deductible`, `risk_score`, `asset_type`, `territory` |

## Target Metrics

The SDK will synthesize metric views for:
- **Loss Ratio** — incurred claims / earned premium
- **Gross Written Premium (GWP)** — total premium before cessions
- **Net Written Premium (NWP)** — premium retained after cessions
- **Combined Ratio** — loss ratio + expense ratio
- **Reserve Adequacy** — reserves vs incurred
- **Ceded Premium Ratio** — ceded / GWP
- **Renewal Retention Rate** — bound renewals / total renewals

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

Edit `sdk_config.json` — change these values to match your environment:

```json
{
  "target_catalog": "<YOUR_CATALOG>",
  "target_schema": "specialty_insurance",
  "domain_name": "<YOUR_DOMAIN>",
  "domain_context": "Specialty insurance broking analytics across Marine, Aviation, and Construction lines of business. Covers policy lifecycle, claims management, renewal pipeline, and exposure analysis for commercial and specialty risk. Key metrics include loss ratio, gross written premium (GWP), net written premium (NWP), combined ratio, reserve adequacy, ceded premium ratio, and renewal retention rate. Personas include underwriters, actuarial analysts, risk analytics leads, and placement brokers.",
  "source_tables": [
    "<YOUR_CATALOG>.specialty_insurance.policies",
    "<YOUR_CATALOG>.specialty_insurance.claims",
    "<YOUR_CATALOG>.specialty_insurance.renewals",
    "<YOUR_CATALOG>.specialty_insurance.exposures"
  ],
  "max_metric_views_per_agent": 50
}
```

Replace `<YOUR_CATALOG>` with your target catalog name (e.g., `my_catalog_dev`) and `<YOUR_DOMAIN>` with the domain name used in your metastore (e.g., `mkgs_insurance`, the tag key of the matching Discover domain).

#### Step 2: Generate the Synthetic Data

Open `notebooks/generate_synthetic_data` on serverless. Before running, find-and-replace `hls_fde_dev` with your catalog name throughout the notebook. Then run all cells. Verify the row counts in the last cell.

#### Step 3: Scaffold the Project with the SDK Init Notebook

**Important:** Run the init notebook from a copy outside both the SDK and this repo.

1. Copy the SDK's `notebooks/init_ontology_project` to a scratch location (e.g., `/Workspace/Users/<you>/scratch/init_ontology_project`).
2. Open it on serverless and fill the widgets:

| Widget | Value |
|---|---|
| `domain_name` | `<YOUR_DOMAIN>` (same value as `sdk_config.json`, e.g., `mkgs_insurance`) |
| `domain_context` | (paste from `sdk_config.json`) |
| `target_catalog` | `<YOUR_CATALOG>` |
| `target_schema` | `specialty_insurance` |
| `source_tables` | `<YOUR_CATALOG>.specialty_insurance.policies,<YOUR_CATALOG>.specialty_insurance.claims,<YOUR_CATALOG>.specialty_insurance.renewals,<YOUR_CATALOG>.specialty_insurance.exposures` |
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

4. After scaffolding, add `skills` to `sdk_config.json` by hand:
   ```json
   "skills": {
     "catalog": "<SDK_CATALOG>",
     "schema": "<SDK_SCHEMA>"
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

3. Start the build job. The SDK will autonomously run through ~9 waves:
   - **Wave 0:** Inputs check
   - **Wave 1:** Discovery (domain research, glossary terms, data profiles)
   - **Wave 2:** Metric view synthesis
   - **Wave 3:** Metric view registration and testing
   - **Wave 4:** Agent curation and deployment
   - **Wave 5–9:** Tuning iterations (benchmark, tune, re-benchmark until accuracy converges)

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
- "What is the loss ratio by line of business for the current policy year?"
- "Show me the top 10 cedants by gross written premium"
- "Which renewals are at risk of being lost to a competitor?"
- "What is our reserve adequacy across the marine book?"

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

## License

See [LICENSE](LICENSE).
