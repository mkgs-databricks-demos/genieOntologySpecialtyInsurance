# Databricks notebook source
# DBTITLE 1,Overview
# MAGIC %md
# MAGIC # Specialty Insurance — Synthetic Data Generation
# MAGIC
# MAGIC Creates and populates four source tables (`policies`, `claims`, `renewals`, `exposures`) in
# MAGIC `<catalog>.<schema>` with synthetic specialty insurance data across Marine, Aviation, and Construction lines.
# MAGIC
# MAGIC **Parameters** (set in the notebook Parameters panel):
# MAGIC * `catalog_use` — target Unity Catalog catalog (default `hls_fde_dev`)
# MAGIC * `schema_use` — target schema (default `specialty_insurance`)
# MAGIC * `domain_tag_key` — governed tag key for the domain tag (default `mkgs_insurance`)
# MAGIC * `domain_tag_line` — insurance line used as the tag value prefix (default `specialty`), producing values like `specialty_policies`. Values must be allowed by the governed tag.
# MAGIC
# MAGIC The next cell loads these into session variables (`catalog_name`, `schema_name`, `domain_tag_key`, `domain_tag_line`) and validates the tag inputs; all table references use `IDENTIFIER(catalog_name || '.' || schema_name || '.<table>')`, so no find-and-replace is needed. Run the variable cell first.
# MAGIC
# MAGIC **Run on:** Serverless or any SQL warehouse
# MAGIC
# MAGIC **Author:** Matthew Giglia | Field Engineering

# COMMAND ----------

# DBTITLE 1,Set catalog, schema, and domain tag variables
# MAGIC %sql
# MAGIC -- Session variables populated from the notebook parameters.
# MAGIC -- Tables are referenced via IDENTIFIER(catalog_name || '.' || schema_name || '.<table>').
# MAGIC -- The domain tag is applied as <domain_tag_key> = '<domain_tag_line>_<table>' (e.g. mkgs_insurance = 'specialty_policies').
# MAGIC DECLARE OR REPLACE VARIABLE catalog_name STRING;
# MAGIC DECLARE OR REPLACE VARIABLE schema_name STRING;
# MAGIC DECLARE OR REPLACE VARIABLE domain_tag_key STRING;
# MAGIC DECLARE OR REPLACE VARIABLE domain_tag_line STRING;
# MAGIC
# MAGIC SET VAR catalog_name = :catalog_use;
# MAGIC SET VAR schema_name = :schema_use;
# MAGIC SET VAR domain_tag_key = :domain_tag_key;
# MAGIC SET VAR domain_tag_line = :domain_tag_line;
# MAGIC
# MAGIC -- Tag key/value are spliced into dynamic SQL in the tags cell, so restrict them to safe characters
# MAGIC SELECT
# MAGIC   catalog_name,
# MAGIC   schema_name,
# MAGIC   domain_tag_key,
# MAGIC   domain_tag_line,
# MAGIC   assert_true(domain_tag_key RLIKE '^[A-Za-z0-9_./-]+$', 'domain_tag_key may only contain letters, digits, _ . / -') AS key_ok,
# MAGIC   assert_true(domain_tag_line RLIKE '^[A-Za-z0-9_]+$', 'domain_tag_line may only contain letters, digits, _') AS line_ok;

# COMMAND ----------

# DBTITLE 1,Create schema
# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS IDENTIFIER(catalog_name || '.' || schema_name)
# MAGIC COMMENT 'Synthetic specialty insurance data for Genie Ontology demo. Marine, Aviation, and Construction lines of business.';

# COMMAND ----------

# DBTITLE 1,Create policies table
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE IDENTIFIER(catalog_name || '.' || schema_name || '.policies') (
# MAGIC   policy_id STRING COMMENT 'Unique policy identifier',
# MAGIC   cedant_name STRING COMMENT 'Name of the insured entity (cedant)',
# MAGIC   facility_name STRING COMMENT 'Broking facility or program name',
# MAGIC   line_of_business STRING COMMENT 'Specialty line: Marine, Aviation, Construction',
# MAGIC   sub_line STRING COMMENT 'Sub-specialty within the line of business',
# MAGIC   inception_date DATE COMMENT 'Policy inception date',
# MAGIC   expiry_date DATE COMMENT 'Policy expiry date',
# MAGIC   gwp DECIMAL(15,2) COMMENT 'Gross written premium in USD',
# MAGIC   nwp DECIMAL(15,2) COMMENT 'Net written premium (after cessions) in USD',
# MAGIC   ceded_premium DECIMAL(15,2) COMMENT 'Premium ceded to reinsurers in USD',
# MAGIC   retention_ratio DECIMAL(5,4) COMMENT 'Proportion of premium retained (NWP / GWP)',
# MAGIC   currency STRING COMMENT 'Original currency code (ISO 4217)',
# MAGIC   country_code STRING COMMENT 'Country of risk (ISO 3166-1 alpha-2)',
# MAGIC   broker_name STRING COMMENT 'Placing broker name',
# MAGIC   underwriter_name STRING COMMENT 'Lead underwriter name',
# MAGIC   carrier_name STRING COMMENT 'Lead carrier or insurer',
# MAGIC   policy_status STRING COMMENT 'Current status: Active, Expired, Cancelled',
# MAGIC   renewal_flag BOOLEAN COMMENT 'True if this policy is a renewal of a prior policy'
# MAGIC )
# MAGIC COMMENT 'Specialty insurance policies across Marine, Aviation, and Construction lines of business.';

# COMMAND ----------

# DBTITLE 1,Populate policies
# MAGIC %sql
# MAGIC INSERT INTO IDENTIFIER(catalog_name || '.' || schema_name || '.policies')
# MAGIC WITH cedants AS (
# MAGIC   SELECT explode(array(
# MAGIC     'Nordic Shipping Group', 'Pacific Maritime Holdings', 'Atlantic Container Lines',
# MAGIC     'Mediterranean Cargo Corp', 'Baltic Tanker Fleet', 'Southern Ocean Logistics',
# MAGIC     'Global Hull Enterprises', 'Oceanic P&I Mutual', 'TransPacific Carriers',
# MAGIC     'EuroMarine Services', 'Coastal Freight Alliance', 'DeepSea Operations Ltd',
# MAGIC     'SkyBridge Aviation', 'Continental Air Cargo', 'Meridian Flight Services',
# MAGIC     'Atlas Aerospace Group', 'Horizon Air Holdings', 'Summit Aviation Partners',
# MAGIC     'Ironclad Construction', 'Pinnacle Build Group', 'Foundation Engineering Corp',
# MAGIC     'Skyline Developments', 'Bedrock Infrastructure', 'Apex Contractors Ltd'
# MAGIC   )) AS cedant_name
# MAGIC ),
# MAGIC lines AS (
# MAGIC   SELECT * FROM VALUES
# MAGIC     ('Marine', 'Hull'), ('Marine', 'Cargo'), ('Marine', 'P&I'),
# MAGIC     ('Marine', 'Marine Liability'), ('Marine', 'Offshore Energy'),
# MAGIC     ('Aviation', 'Airlines'), ('Aviation', 'General Aviation'),
# MAGIC     ('Aviation', 'Aerospace Products'), ('Aviation', 'Airport Liability'),
# MAGIC     ('Aviation', 'Space'),
# MAGIC     ('Construction', 'CAR/EAR'), ('Construction', 'Professional Indemnity'),
# MAGIC     ('Construction', 'Surety'), ('Construction', 'Delay in Start-Up'),
# MAGIC     ('Construction', 'Environmental')
# MAGIC   AS t(line_of_business, sub_line)
# MAGIC ),
# MAGIC carriers AS (
# MAGIC   SELECT explode(array(
# MAGIC     'Lloyds Syndicate 2001', 'Lloyds Syndicate 4472', 'Swiss Re Corporate',
# MAGIC     'Munich Re Specialty', 'Allianz Global Corporate', 'AXA XL',
# MAGIC     'Zurich Insurance Group', 'Berkshire Hathaway Specialty', 'Chubb Limited',
# MAGIC     'Tokio Marine Kiln', 'MS Amlin', 'Beazley Group'
# MAGIC   )) AS carrier_name
# MAGIC ),
# MAGIC brokers AS (
# MAGIC   SELECT explode(array(
# MAGIC     'Marsh McLennan', 'Aon Reinsurance', 'Gallagher Re',
# MAGIC     'Howden Group', 'Lockton Companies', 'BMS Group'
# MAGIC   )) AS broker_name
# MAGIC ),
# MAGIC underwriters AS (
# MAGIC   SELECT explode(array(
# MAGIC     'J. Richardson', 'S. Patel', 'M. Johansson', 'A. Chen',
# MAGIC     'R. Williams', 'K. Nakamura', 'L. Fernandez', 'D. OBrien'
# MAGIC   )) AS underwriter_name
# MAGIC ),
# MAGIC base AS (
# MAGIC   SELECT
# MAGIC     c.cedant_name,
# MAGIC     l.line_of_business,
# MAGIC     l.sub_line,
# MAGIC     ca.carrier_name,
# MAGIC     b.broker_name,
# MAGIC     u.underwriter_name,
# MAGIC     date_add('2022-01-01', cast(rand() * 1460 AS INT)) AS inception_date,
# MAGIC     round(50000 + rand() * 4950000, 2) AS gwp,
# MAGIC     round(0.55 + rand() * 0.35, 4) AS retention_ratio,
# MAGIC     CASE WHEN rand() < 0.7 THEN 'Active' WHEN rand() < 0.9 THEN 'Expired' ELSE 'Cancelled' END AS policy_status,
# MAGIC     rand() < 0.6 AS renewal_flag,
# MAGIC     CASE WHEN rand() < 0.4 THEN 'USD' WHEN rand() < 0.7 THEN 'GBP' WHEN rand() < 0.9 THEN 'EUR' ELSE 'JPY' END AS currency,
# MAGIC     CASE WHEN rand() < 0.3 THEN 'GB' WHEN rand() < 0.5 THEN 'US' WHEN rand() < 0.65 THEN 'DE'
# MAGIC          WHEN rand() < 0.75 THEN 'JP' WHEN rand() < 0.85 THEN 'SG' ELSE 'NO' END AS country_code
# MAGIC   FROM cedants c
# MAGIC   CROSS JOIN lines l
# MAGIC   CROSS JOIN carriers ca
# MAGIC   CROSS JOIN brokers b
# MAGIC   CROSS JOIN underwriters u
# MAGIC   WHERE rand() < 0.012
# MAGIC )
# MAGIC -- policy_id must be unique: row_number() gives a dense 1..N sequence. (monotonically_increasing_id()
# MAGIC -- encodes the partition in the high bits, and lpad(..., 6) truncated those values, collapsing each
# MAGIC -- non-zero partition to a single repeated id.)
# MAGIC SELECT
# MAGIC   concat('POL-', lpad(cast(row_number() OVER (ORDER BY inception_date, cedant_name, sub_line, carrier_name, broker_name, underwriter_name) AS STRING), 6, '0')) AS policy_id,
# MAGIC   cedant_name,
# MAGIC   concat(sub_line, ' Facility - ', substr(cedant_name, 1, 10)) AS facility_name,
# MAGIC   line_of_business,
# MAGIC   sub_line,
# MAGIC   inception_date,
# MAGIC   date_add(inception_date, 365) AS expiry_date,
# MAGIC   gwp,
# MAGIC   round(gwp * retention_ratio, 2) AS nwp,
# MAGIC   round(gwp * (1 - retention_ratio), 2) AS ceded_premium,
# MAGIC   retention_ratio,
# MAGIC   currency,
# MAGIC   country_code,
# MAGIC   broker_name,
# MAGIC   underwriter_name,
# MAGIC   carrier_name,
# MAGIC   policy_status,
# MAGIC   renewal_flag
# MAGIC FROM base;

# COMMAND ----------

# DBTITLE 1,Validate policy_id is unique
# MAGIC %sql
# MAGIC -- Fail fast if policy_id is not unique: claims, renewals and exposures join to policies on it,
# MAGIC -- and a repeated key makes every join many_to_many.
# MAGIC SELECT assert_true(count(*) = count(DISTINCT policy_id), 'policies.policy_id is not unique') AS policy_id_unique,
# MAGIC        count(*) AS policy_rows,
# MAGIC        count(DISTINCT policy_id) AS distinct_policy_ids
# MAGIC FROM IDENTIFIER(catalog_name || '.' || schema_name || '.policies');

# COMMAND ----------

# DBTITLE 1,Create claims table
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE IDENTIFIER(catalog_name || '.' || schema_name || '.claims') (
# MAGIC   claim_id STRING COMMENT 'Unique claim identifier',
# MAGIC   policy_id STRING COMMENT 'Foreign key to policies table',
# MAGIC   loss_date DATE COMMENT 'Date the loss event occurred',
# MAGIC   notification_date DATE COMMENT 'Date the claim was notified to the insurer',
# MAGIC   claim_status STRING COMMENT 'Current status: Open, Closed, Reopened, Reserved',
# MAGIC   incurred_amount DECIMAL(15,2) COMMENT 'Total incurred amount (paid + outstanding reserve) in USD',
# MAGIC   paid_amount DECIMAL(15,2) COMMENT 'Amount paid to date in USD',
# MAGIC   reserve_amount DECIMAL(15,2) COMMENT 'Outstanding case reserve in USD',
# MAGIC   ibnr_estimate DECIMAL(15,2) COMMENT 'Incurred but not reported estimate in USD',
# MAGIC   loss_type STRING COMMENT 'Category of loss event',
# MAGIC   adjuster_name STRING COMMENT 'Claims adjuster assigned',
# MAGIC   severity STRING COMMENT 'Severity classification: Low, Medium, High, Catastrophic'
# MAGIC )
# MAGIC COMMENT 'Claims against specialty insurance policies. Includes paid, reserved, and IBNR amounts.';

# COMMAND ----------

# DBTITLE 1,Populate claims
# MAGIC %sql
# MAGIC INSERT INTO IDENTIFIER(catalog_name || '.' || schema_name || '.claims')
# MAGIC WITH policy_sample AS (
# MAGIC   SELECT policy_id, line_of_business, sub_line, inception_date, gwp
# MAGIC   FROM IDENTIFIER(catalog_name || '.' || schema_name || '.policies')
# MAGIC   WHERE rand() < 0.6
# MAGIC ),
# MAGIC loss_types AS (
# MAGIC   SELECT * FROM VALUES
# MAGIC     ('Marine', 'Hull Damage'), ('Marine', 'Cargo Loss'), ('Marine', 'Collision'),
# MAGIC     ('Marine', 'Grounding'), ('Marine', 'Piracy'), ('Marine', 'Weather Damage'),
# MAGIC     ('Aviation', 'Aircraft Damage'), ('Aviation', 'Third Party Liability'),
# MAGIC     ('Aviation', 'Passenger Liability'), ('Aviation', 'Ground Damage'),
# MAGIC     ('Construction', 'Property Damage'), ('Construction', 'Third Party Injury'),
# MAGIC     ('Construction', 'Design Defect'), ('Construction', 'Delay'), ('Construction', 'Environmental Spill')
# MAGIC   AS t(line_of_business, loss_type)
# MAGIC ),
# MAGIC adjusters AS (
# MAGIC   SELECT explode(array('Crawford & Co', 'McLarens', 'Sedgwick', 'Charles Taylor', 'Cunningham Lindsey')) AS adjuster_name
# MAGIC ),
# MAGIC claims_raw AS (
# MAGIC   SELECT
# MAGIC     p.policy_id,
# MAGIC     lt.loss_type,
# MAGIC     a.adjuster_name,
# MAGIC     date_add(p.inception_date, cast(rand() * 300 AS INT)) AS loss_date,
# MAGIC     round(p.gwp * (0.05 + rand() * 0.8), 2) AS incurred_amount,
# MAGIC     CASE WHEN rand() < 0.4 THEN 'Closed' WHEN rand() < 0.7 THEN 'Open'
# MAGIC          WHEN rand() < 0.85 THEN 'Reserved' ELSE 'Reopened' END AS claim_status,
# MAGIC     CASE WHEN rand() < 0.5 THEN 'Low' WHEN rand() < 0.8 THEN 'Medium'
# MAGIC          WHEN rand() < 0.95 THEN 'High' ELSE 'Catastrophic' END AS severity
# MAGIC   FROM policy_sample p
# MAGIC   JOIN loss_types lt ON p.line_of_business = lt.line_of_business
# MAGIC   CROSS JOIN adjusters a
# MAGIC   -- rand() is not allowed in JOIN conditions; sample in WHERE instead (0.35 * 0.25)
# MAGIC   WHERE rand() < 0.35 * 0.25
# MAGIC )
# MAGIC SELECT
# MAGIC   concat('CLM-', lpad(cast(monotonically_increasing_id() AS STRING), 6, '0')) AS claim_id,
# MAGIC   policy_id,
# MAGIC   loss_date,
# MAGIC   date_add(loss_date, cast(rand() * 30 AS INT)) AS notification_date,
# MAGIC   claim_status,
# MAGIC   incurred_amount,
# MAGIC   CASE WHEN claim_status = 'Closed' THEN incurred_amount
# MAGIC        ELSE round(incurred_amount * (0.1 + rand() * 0.6), 2) END AS paid_amount,
# MAGIC   CASE WHEN claim_status = 'Closed' THEN 0
# MAGIC        ELSE round(incurred_amount * (0.2 + rand() * 0.4), 2) END AS reserve_amount,
# MAGIC   round(incurred_amount * (0.05 + rand() * 0.15), 2) AS ibnr_estimate,
# MAGIC   loss_type,
# MAGIC   adjuster_name,
# MAGIC   severity
# MAGIC FROM claims_raw;

# COMMAND ----------

# DBTITLE 1,Create renewals table
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE IDENTIFIER(catalog_name || '.' || schema_name || '.renewals') (
# MAGIC   renewal_id STRING COMMENT 'Unique renewal identifier',
# MAGIC   policy_id STRING COMMENT 'Foreign key to the expiring policy',
# MAGIC   renewal_date DATE COMMENT 'Target renewal date',
# MAGIC   prior_gwp DECIMAL(15,2) COMMENT 'GWP of the expiring policy in USD',
# MAGIC   quoted_gwp DECIMAL(15,2) COMMENT 'Quoted GWP for the renewal in USD',
# MAGIC   rate_change_pct DECIMAL(5,2) COMMENT 'Rate change percentage vs prior year',
# MAGIC   loss_ratio_prior_3yr DECIMAL(5,4) COMMENT 'Loss ratio over the prior 3 policy years',
# MAGIC   exposure_change_pct DECIMAL(5,2) COMMENT 'Change in exposure vs prior year',
# MAGIC   renewal_status STRING COMMENT 'Status: Quoted, Bound, Declined, Lost to Competitor',
# MAGIC   competing_carrier STRING COMMENT 'Primary competing carrier if known',
# MAGIC   broker_recommendation STRING COMMENT 'Broker recommendation: Renew, Shop, Restructure'
# MAGIC )
# MAGIC COMMENT 'Renewal pipeline for specialty insurance policies. Tracks rate changes, loss history, and competitive dynamics.';

# COMMAND ----------

# DBTITLE 1,Populate renewals
# MAGIC %sql
# MAGIC INSERT INTO IDENTIFIER(catalog_name || '.' || schema_name || '.renewals')
# MAGIC WITH renewal_candidates AS (
# MAGIC   SELECT policy_id, expiry_date, gwp, line_of_business, carrier_name
# MAGIC   FROM IDENTIFIER(catalog_name || '.' || schema_name || '.policies')
# MAGIC   WHERE policy_status IN ('Active', 'Expired')
# MAGIC     AND rand() < 0.7
# MAGIC )
# MAGIC SELECT
# MAGIC   concat('RNW-', lpad(cast(monotonically_increasing_id() AS STRING), 6, '0')) AS renewal_id,
# MAGIC   policy_id,
# MAGIC   expiry_date AS renewal_date,
# MAGIC   gwp AS prior_gwp,
# MAGIC   round(gwp * (0.85 + rand() * 0.35), 2) AS quoted_gwp,
# MAGIC   round(-10 + rand() * 25, 2) AS rate_change_pct,
# MAGIC   round(0.3 + rand() * 0.5, 4) AS loss_ratio_prior_3yr,
# MAGIC   round(-5 + rand() * 15, 2) AS exposure_change_pct,
# MAGIC   CASE WHEN rand() < 0.45 THEN 'Bound' WHEN rand() < 0.7 THEN 'Quoted'
# MAGIC        WHEN rand() < 0.85 THEN 'Lost to Competitor' ELSE 'Declined' END AS renewal_status,
# MAGIC   CASE WHEN rand() < 0.3 THEN 'Swiss Re Corporate'
# MAGIC        WHEN rand() < 0.5 THEN 'Munich Re Specialty'
# MAGIC        WHEN rand() < 0.7 THEN 'AXA XL'
# MAGIC        ELSE NULL END AS competing_carrier,
# MAGIC   CASE WHEN rand() < 0.5 THEN 'Renew' WHEN rand() < 0.8 THEN 'Shop' ELSE 'Restructure' END AS broker_recommendation
# MAGIC FROM renewal_candidates;

# COMMAND ----------

# DBTITLE 1,Create exposures table
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE IDENTIFIER(catalog_name || '.' || schema_name || '.exposures') (
# MAGIC   exposure_id STRING COMMENT 'Unique exposure identifier',
# MAGIC   policy_id STRING COMMENT 'Foreign key to policies table',
# MAGIC   asset_name STRING COMMENT 'Name of the insured asset (vessel, aircraft, project)',
# MAGIC   asset_type STRING COMMENT 'Type of asset',
# MAGIC   sum_insured DECIMAL(15,2) COMMENT 'Total sum insured for this asset in USD',
# MAGIC   deductible DECIMAL(15,2) COMMENT 'Deductible amount in USD',
# MAGIC   territory STRING COMMENT 'Primary operating territory or region',
# MAGIC   risk_score DECIMAL(3,1) COMMENT 'Internal risk score (1.0 = low, 10.0 = high)',
# MAGIC   classification STRING COMMENT 'Classification society or rating (e.g., Lloyds Register, DNV)'
# MAGIC )
# MAGIC COMMENT 'Exposure details for insured assets across specialty lines. Includes vessels, aircraft, and construction projects.';

# COMMAND ----------

# DBTITLE 1,Populate exposures
# MAGIC %sql
# MAGIC INSERT INTO IDENTIFIER(catalog_name || '.' || schema_name || '.exposures')
# MAGIC WITH marine_assets AS (
# MAGIC   SELECT * FROM VALUES
# MAGIC     ('Bulk Carrier', 'North Atlantic'), ('Container Ship', 'Asia-Pacific'),
# MAGIC     ('Tanker', 'Middle East Gulf'), ('Offshore Platform', 'North Sea'),
# MAGIC     ('LNG Carrier', 'Global'), ('Ro-Ro Vessel', 'Baltic Sea'),
# MAGIC     ('Fishing Vessel', 'South Pacific'), ('Yacht', 'Mediterranean')
# MAGIC   AS t(asset_type, territory)
# MAGIC ),
# MAGIC aviation_assets AS (
# MAGIC   SELECT * FROM VALUES
# MAGIC     ('Commercial Aircraft', 'Global'), ('Cargo Aircraft', 'Trans-Atlantic'),
# MAGIC     ('Helicopter', 'Offshore'), ('Business Jet', 'North America'),
# MAGIC     ('Satellite', 'LEO'), ('Airport', 'Europe')
# MAGIC   AS t(asset_type, territory)
# MAGIC ),
# MAGIC construction_assets AS (
# MAGIC   SELECT * FROM VALUES
# MAGIC     ('High-Rise', 'London'), ('Bridge', 'Southeast Asia'),
# MAGIC     ('Tunnel', 'Europe'), ('Power Plant', 'Middle East'),
# MAGIC     ('Data Center', 'North America'), ('Rail Infrastructure', 'UK')
# MAGIC   AS t(asset_type, territory)
# MAGIC ),
# MAGIC all_assets AS (
# MAGIC   SELECT 'Marine' AS line_of_business, asset_type, territory FROM marine_assets
# MAGIC   UNION ALL
# MAGIC   SELECT 'Aviation', asset_type, territory FROM aviation_assets
# MAGIC   UNION ALL
# MAGIC   SELECT 'Construction', asset_type, territory FROM construction_assets
# MAGIC ),
# MAGIC policy_exposures AS (
# MAGIC   SELECT p.policy_id, p.line_of_business, p.cedant_name, p.gwp, a.asset_type, a.territory
# MAGIC   FROM IDENTIFIER(catalog_name || '.' || schema_name || '.policies') p
# MAGIC   JOIN all_assets a ON p.line_of_business = a.line_of_business
# MAGIC   -- rand() is not allowed in JOIN conditions; sample in WHERE instead
# MAGIC   WHERE rand() < 0.2
# MAGIC )
# MAGIC SELECT
# MAGIC   concat('EXP-', lpad(cast(monotonically_increasing_id() AS STRING), 6, '0')) AS exposure_id,
# MAGIC   policy_id,
# MAGIC   concat(asset_type, ' - ', substr(cedant_name, 1, 15)) AS asset_name,
# MAGIC   asset_type,
# MAGIC   round(gwp * (3 + rand() * 20), 2) AS sum_insured,
# MAGIC   round(gwp * (0.01 + rand() * 0.05), 2) AS deductible,
# MAGIC   territory,
# MAGIC   round(1.0 + rand() * 9.0, 1) AS risk_score,
# MAGIC   CASE WHEN rand() < 0.25 THEN 'Lloyds Register' WHEN rand() < 0.5 THEN 'DNV'
# MAGIC        WHEN rand() < 0.7 THEN 'Bureau Veritas' WHEN rand() < 0.85 THEN 'ABS'
# MAGIC        ELSE 'ClassNK' END AS classification
# MAGIC FROM policy_exposures;

# COMMAND ----------

# DBTITLE 1,Apply table tags
# MAGIC %sql
# MAGIC -- SET TAGS only accepts literal keys/values, so build each statement dynamically from the
# MAGIC -- validated domain_tag_key / domain_tag_line variables and run it with EXECUTE IMMEDIATE.
# MAGIC DECLARE OR REPLACE VARIABLE tag_stmt STRING;
# MAGIC
# MAGIC SET VAR tag_stmt = format_string(
# MAGIC   "ALTER TABLE IDENTIFIER(:tbl) SET TAGS ('%s' = '%s_policies', 'data_type' = 'policies', 'line_of_business' = 'marine,aviation,construction')",
# MAGIC   domain_tag_key, domain_tag_line);
# MAGIC EXECUTE IMMEDIATE tag_stmt USING (catalog_name || '.' || schema_name || '.policies') AS tbl;
# MAGIC
# MAGIC SET VAR tag_stmt = format_string(
# MAGIC   "ALTER TABLE IDENTIFIER(:tbl) SET TAGS ('%s' = '%s_claims', 'data_type' = 'claims')",
# MAGIC   domain_tag_key, domain_tag_line);
# MAGIC EXECUTE IMMEDIATE tag_stmt USING (catalog_name || '.' || schema_name || '.claims') AS tbl;
# MAGIC
# MAGIC SET VAR tag_stmt = format_string(
# MAGIC   "ALTER TABLE IDENTIFIER(:tbl) SET TAGS ('%s' = '%s_renewals', 'data_type' = 'renewals')",
# MAGIC   domain_tag_key, domain_tag_line);
# MAGIC EXECUTE IMMEDIATE tag_stmt USING (catalog_name || '.' || schema_name || '.renewals') AS tbl;
# MAGIC
# MAGIC SET VAR tag_stmt = format_string(
# MAGIC   "ALTER TABLE IDENTIFIER(:tbl) SET TAGS ('%s' = '%s_exposures', 'data_type' = 'exposures')",
# MAGIC   domain_tag_key, domain_tag_line);
# MAGIC EXECUTE IMMEDIATE tag_stmt USING (catalog_name || '.' || schema_name || '.exposures') AS tbl;
# MAGIC
# MAGIC SELECT table_name, tag_name, tag_value
# MAGIC FROM system.information_schema.table_tags
# MAGIC -- session. prefix needed: these column names shadow the session variables
# MAGIC WHERE catalog_name = session.catalog_name AND schema_name = session.schema_name
# MAGIC ORDER BY table_name, tag_name;

# COMMAND ----------

# DBTITLE 1,Verify row counts
# MAGIC %sql
# MAGIC SELECT 'policies' AS table_name, count(*) AS row_count FROM IDENTIFIER(catalog_name || '.' || schema_name || '.policies')
# MAGIC UNION ALL
# MAGIC SELECT 'claims', count(*) FROM IDENTIFIER(catalog_name || '.' || schema_name || '.claims')
# MAGIC UNION ALL
# MAGIC SELECT 'renewals', count(*) FROM IDENTIFIER(catalog_name || '.' || schema_name || '.renewals')
# MAGIC UNION ALL
# MAGIC SELECT 'exposures', count(*) FROM IDENTIFIER(catalog_name || '.' || schema_name || '.exposures');