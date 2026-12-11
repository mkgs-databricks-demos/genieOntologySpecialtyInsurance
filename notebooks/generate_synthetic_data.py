# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# DBTITLE 1,Overview
# MAGIC %md
# MAGIC # Specialty Insurance — Synthetic Data Generation
# MAGIC
# MAGIC Creates and populates six source tables in `<catalog>.<schema>` with synthetic data for **one specialty carrier's underwriting book** across Marine, Aviation and Construction. The point of view is the carrier's underwriting team: the book is written through the group's own writing entities (`Company Syndicate 1234`, `Company Europe SE`, ...), brokers are the distribution channel, and real market names appear only as renewal competitors.
# MAGIC
# MAGIC | Table | Grain | Purpose |
# MAGIC |---|---|---|
# MAGIC | `policies` | one row per policy | Written, earned, ceded and net premium; brokerage and other underwriting expenses; status as of the as-of date |
# MAGIC | `submissions` | one row per submission | Submission funnel (Received, Quoted, Bound, Declined, Not Taken Up); every policy comes from exactly one Bound submission |
# MAGIC | `claims` | one row per claim | Current gross and net position of each claim as of the as-of date |
# MAGIC | `claim_valuations` | one row per claim per quarter-end, plus the as-of date | Development history for reserve adequacy and triangles (accident year and underwriting year) |
# MAGIC | `renewals` | one row per renewal | Renewal pipeline with rate change, exposure change, prior loss ratio and competitor |
# MAGIC | `exposures` | one row per insured asset | Sum insured, deductible, territory and risk score |
# MAGIC
# MAGIC **Parameters** (notebook widgets, created in the next cell):
# MAGIC * `catalog_use` — target Unity Catalog catalog (default `hls_fde_dev`)
# MAGIC * `schema_use` — target schema (default `specialty_insurance`)
# MAGIC * `domain_tag_key` — governed tag key for the domain tag (default `mkgs_insurance`)
# MAGIC * `domain_tag_line` — tag value prefix (default `specialty`), producing values like `specialty_policies`. Every value (`<line>_policies`, `_submissions`, `_claims`, `_claim_valuations`, `_renewals`, `_exposures`) must be allowed by the governed tag before the tag cell runs.
# MAGIC * `as_of_date` — the date the book is observed (`yyyy-MM-dd`). **Blank means the day before the run date.** Pass an explicit date to reproduce a data set exactly.
# MAGIC
# MAGIC All dates are relative to the as-of date: inceptions fall in the 4 years ending on it, and policy, claim, renewal and submission status, earned premium and valuations are all computed as of it. Every `rand()` is seeded, so the same parameters on the same query plan produce the same data.
# MAGIC
# MAGIC All table references use `IDENTIFIER(catalog_name || '.' || schema_name || '.<table>')`; no find-and-replace is needed. Run the cells top to bottom.
# MAGIC
# MAGIC **Run on:** Serverless notebook compute
# MAGIC
# MAGIC **Author:** Matthew Giglia | Field Engineering

# COMMAND ----------

# DBTITLE 1,Notebook parameters
dbutils.widgets.text("catalog_use", "hls_fde_dev", "Catalog")
dbutils.widgets.text("schema_use", "specialty_insurance", "Schema")
dbutils.widgets.text("domain_tag_key", "mkgs_insurance", "Governed tag key")
dbutils.widgets.text("domain_tag_line", "specialty", "Tag value prefix (line)")
dbutils.widgets.text("as_of_date", "", "As-of date yyyy-MM-dd (blank = yesterday)")

# COMMAND ----------

# DBTITLE 1,Set catalog, schema, tag and as-of date variables
# MAGIC %sql
# MAGIC -- Session variables populated from the notebook parameters.
# MAGIC -- Tables are referenced via IDENTIFIER(catalog_name || '.' || schema_name || '.<table>').
# MAGIC -- The domain tag is applied as <domain_tag_key> = '<domain_tag_line>_<table>' (e.g. mkgs_insurance = 'specialty_policies').
# MAGIC -- as_of: the date the book is observed; blank as_of_date means the day before the run date.
# MAGIC DECLARE OR REPLACE VARIABLE catalog_name STRING;
# MAGIC DECLARE OR REPLACE VARIABLE schema_name STRING;
# MAGIC DECLARE OR REPLACE VARIABLE domain_tag_key STRING;
# MAGIC DECLARE OR REPLACE VARIABLE domain_tag_line STRING;
# MAGIC DECLARE OR REPLACE VARIABLE as_of DATE;
# MAGIC
# MAGIC SET VAR catalog_name = :catalog_use;
# MAGIC SET VAR schema_name = :schema_use;
# MAGIC SET VAR domain_tag_key = :domain_tag_key;
# MAGIC SET VAR domain_tag_line = :domain_tag_line;
# MAGIC SET VAR as_of = coalesce(try_to_date(nullif(trim(:as_of_date), '')), date_sub(current_date(), 1));
# MAGIC
# MAGIC -- Tag key/value are spliced into dynamic SQL in the tags cell, so restrict them to safe characters
# MAGIC SELECT
# MAGIC   catalog_name,
# MAGIC   schema_name,
# MAGIC   domain_tag_key,
# MAGIC   domain_tag_line,
# MAGIC   as_of,
# MAGIC   assert_true(domain_tag_key RLIKE '^[A-Za-z0-9_./-]+$', 'domain_tag_key may only contain letters, digits, _ . / -') AS key_ok,
# MAGIC   assert_true(domain_tag_line RLIKE '^[A-Za-z0-9_]+$', 'domain_tag_line may only contain letters, digits, _') AS line_ok,
# MAGIC   assert_true(nullif(trim(:as_of_date), '') IS NULL OR try_to_date(trim(:as_of_date)) IS NOT NULL, 'as_of_date must be blank or a yyyy-MM-dd date') AS as_of_format_ok,
# MAGIC   assert_true(as_of <= current_date(), 'as_of_date cannot be in the future') AS as_of_ok;

# COMMAND ----------

# DBTITLE 1,Create schema
# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS IDENTIFIER(catalog_name || '.' || schema_name)
# MAGIC COMMENT 'Synthetic specialty insurance data for the Genie Ontology demo: one carrier''s underwriting book across Marine, Aviation and Construction.';

# COMMAND ----------

# DBTITLE 1,Create policies table
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE IDENTIFIER(catalog_name || '.' || schema_name || '.policies') (
# MAGIC   policy_id STRING COMMENT 'Unique policy identifier',
# MAGIC   cedant_name STRING COMMENT 'Name of the insured (the client the broker places on behalf of)',
# MAGIC   facility_name STRING COMMENT 'Facility or program the policy was written under',
# MAGIC   line_of_business STRING COMMENT 'Specialty line: Marine, Aviation, Construction',
# MAGIC   sub_line STRING COMMENT 'Sub-specialty (class) within the line of business',
# MAGIC   writing_entity STRING COMMENT 'The carrier group entity that wrote the policy (syndicate or insurance company)',
# MAGIC   underwriting_year INT COMMENT 'Underwriting year (year of account): the year of inception',
# MAGIC   inception_date DATE COMMENT 'Policy inception date',
# MAGIC   expiry_date DATE COMMENT 'Policy expiry date (inception + 365 days)',
# MAGIC   cancellation_date DATE COMMENT 'Mid-term cancellation date; NULL unless the policy was cancelled',
# MAGIC   gwp DECIMAL(15,2) COMMENT 'Gross written premium in USD',
# MAGIC   nwp DECIMAL(15,2) COMMENT 'Net written premium (GWP less ceded premium) in USD',
# MAGIC   ceded_premium DECIMAL(15,2) COMMENT 'Premium ceded to reinsurers (quota share) in USD',
# MAGIC   retention_ratio DECIMAL(5,4) COMMENT 'Share of premium and losses retained net of the quota share (NWP / GWP)',
# MAGIC   earned_premium DECIMAL(15,2) COMMENT 'Gross premium earned pro rata from inception to the earlier of the as-of date, expiry or cancellation, in USD',
# MAGIC   brokerage_commission DECIMAL(15,2) COMMENT 'Brokerage paid to the placing broker in USD (acquisition cost)',
# MAGIC   other_uw_expenses DECIMAL(15,2) COMMENT 'Other underwriting expenses allocated to the policy in USD',
# MAGIC   currency STRING COMMENT 'Original currency code (ISO 4217); amounts are in USD',
# MAGIC   country_code STRING COMMENT 'Country of risk (ISO 3166-1 alpha-2)',
# MAGIC   broker_name STRING COMMENT 'Placing broker (distribution channel)',
# MAGIC   underwriter_name STRING COMMENT 'Underwriter who wrote the policy',
# MAGIC   policy_status STRING COMMENT 'Status as of the as-of date: Active (before expiry), Expired, Cancelled',
# MAGIC   renewal_flag BOOLEAN COMMENT 'True if this policy renewed a prior policy'
# MAGIC )
# MAGIC COMMENT 'Specialty policies written by one carrier group across Marine, Aviation and Construction, observed as of the as-of date.';

# COMMAND ----------

# DBTITLE 1,Populate policies
# MAGIC %sql
# MAGIC INSERT INTO IDENTIFIER(catalog_name || '.' || schema_name || '.policies')
# MAGIC WITH cedants AS (
# MAGIC   SELECT * FROM VALUES
# MAGIC     ('Marine', 'Nordic Shipping Group'), ('Marine', 'Pacific Maritime Holdings'), ('Marine', 'Atlantic Container Lines'),
# MAGIC     ('Marine', 'Mediterranean Cargo Corp'), ('Marine', 'Baltic Tanker Fleet'), ('Marine', 'Southern Ocean Logistics'),
# MAGIC     ('Marine', 'Global Hull Enterprises'), ('Marine', 'Oceanic P&I Mutual'), ('Marine', 'TransPacific Carriers'),
# MAGIC     ('Marine', 'EuroMarine Services'), ('Marine', 'Coastal Freight Alliance'), ('Marine', 'DeepSea Operations Ltd'),
# MAGIC     ('Aviation', 'SkyBridge Aviation'), ('Aviation', 'Continental Air Cargo'), ('Aviation', 'Meridian Flight Services'),
# MAGIC     ('Aviation', 'Atlas Aerospace Group'), ('Aviation', 'Horizon Air Holdings'), ('Aviation', 'Summit Aviation Partners'),
# MAGIC     ('Construction', 'Ironclad Construction'), ('Construction', 'Pinnacle Build Group'), ('Construction', 'Foundation Engineering Corp'),
# MAGIC     ('Construction', 'Skyline Developments'), ('Construction', 'Bedrock Infrastructure'), ('Construction', 'Apex Contractors Ltd')
# MAGIC   AS t(line_of_business, cedant_name)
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
# MAGIC entities AS (
# MAGIC   SELECT explode(array(
# MAGIC     'Company Syndicate 1234', 'Company Europe SE', 'Company Insurance UK Ltd', 'Company Specialty Inc'
# MAGIC   )) AS writing_entity
# MAGIC ),
# MAGIC brokers AS (
# MAGIC   SELECT explode(array(
# MAGIC     'Marsh McLennan', 'Aon', 'Gallagher',
# MAGIC     'Howden Group', 'Lockton Companies', 'BMS Group'
# MAGIC   )) AS broker_name
# MAGIC ),
# MAGIC underwriters AS (
# MAGIC   SELECT explode(array(
# MAGIC     'J. Richardson', 'S. Patel', 'M. Johansson', 'A. Chen',
# MAGIC     'R. Williams', 'K. Nakamura', 'L. Fernandez', 'D. OBrien'
# MAGIC   )) AS underwriter_name
# MAGIC ),
# MAGIC -- One seeded draw per attribute (a single draw feeds each categorical CASE, so the mixes match the thresholds)
# MAGIC draws AS (
# MAGIC   SELECT
# MAGIC     c.cedant_name,
# MAGIC     line_of_business,
# MAGIC     l.sub_line,
# MAGIC     e.writing_entity,
# MAGIC     b.broker_name,
# MAGIC     u.underwriter_name,
# MAGIC     date_sub(as_of, cast(rand(101) * 1460 AS INT)) AS inception_date,
# MAGIC     round(50000 + rand(102) * 4950000, 2) AS gwp,
# MAGIC     round(0.55 + rand(103) * 0.35, 4) AS retention_ratio,
# MAGIC     rand(104) AS u_cancel,
# MAGIC     rand(105) AS u_cancel_point,
# MAGIC     rand(106) < 0.6 AS renewal_flag,
# MAGIC     rand(107) AS u_currency,
# MAGIC     rand(108) AS u_country,
# MAGIC     rand(109) AS u_brokerage,
# MAGIC     rand(110) AS u_other
# MAGIC   FROM cedants c
# MAGIC   JOIN lines l USING (line_of_business)
# MAGIC   CROSS JOIN entities e
# MAGIC   CROSS JOIN brokers b
# MAGIC   CROSS JOIN underwriters u
# MAGIC   WHERE rand(100) < 0.108
# MAGIC ),
# MAGIC dated AS (
# MAGIC   SELECT
# MAGIC     *,
# MAGIC     date_add(inception_date, 365) AS expiry_date,
# MAGIC     -- about 5% of policies with at least 30 days on risk are cancelled mid-term, on or before the as-of date
# MAGIC     CASE WHEN u_cancel < 0.05 AND datediff(least(as_of, date_add(inception_date, 365)), inception_date) > 30
# MAGIC          THEN date_add(inception_date, 30 + cast(u_cancel_point * (datediff(least(as_of, date_add(inception_date, 365)), inception_date) - 30) AS INT))
# MAGIC     END AS cancellation_date
# MAGIC   FROM draws
# MAGIC )
# MAGIC -- policy_id must be unique: row_number() gives a dense 1..N sequence. (monotonically_increasing_id()
# MAGIC -- encodes the partition in the high bits, and lpad(..., 6) truncated those values to repeated ids.)
# MAGIC SELECT
# MAGIC   concat('POL-', lpad(cast(row_number() OVER (ORDER BY inception_date, cedant_name, sub_line, writing_entity, broker_name, underwriter_name, gwp) AS STRING), 6, '0')) AS policy_id,
# MAGIC   cedant_name,
# MAGIC   concat(sub_line, ' Facility - ', substr(cedant_name, 1, 10)) AS facility_name,
# MAGIC   line_of_business,
# MAGIC   sub_line,
# MAGIC   writing_entity,
# MAGIC   year(inception_date) AS underwriting_year,
# MAGIC   inception_date,
# MAGIC   expiry_date,
# MAGIC   cancellation_date,
# MAGIC   gwp,
# MAGIC   round(gwp * retention_ratio, 2) AS nwp,
# MAGIC   round(gwp * (1 - retention_ratio), 2) AS ceded_premium,
# MAGIC   retention_ratio,
# MAGIC   round(gwp * least(1.0, greatest(0.0, datediff(least(as_of, expiry_date, coalesce(cancellation_date, expiry_date)), inception_date) / 365.0)), 2) AS earned_premium,
# MAGIC   round(gwp * (CASE line_of_business WHEN 'Marine' THEN 0.15 WHEN 'Aviation' THEN 0.10 ELSE 0.12 END + u_brokerage * 0.10), 2) AS brokerage_commission,
# MAGIC   round(gwp * (0.05 + u_other * 0.07), 2) AS other_uw_expenses,
# MAGIC   CASE WHEN u_currency < 0.4 THEN 'USD' WHEN u_currency < 0.7 THEN 'GBP' WHEN u_currency < 0.9 THEN 'EUR' ELSE 'JPY' END AS currency,
# MAGIC   CASE WHEN u_country < 0.3 THEN 'GB' WHEN u_country < 0.5 THEN 'US' WHEN u_country < 0.65 THEN 'DE'
# MAGIC        WHEN u_country < 0.75 THEN 'JP' WHEN u_country < 0.85 THEN 'SG' ELSE 'NO' END AS country_code,
# MAGIC   broker_name,
# MAGIC   underwriter_name,
# MAGIC   CASE WHEN cancellation_date IS NOT NULL THEN 'Cancelled'
# MAGIC        WHEN expiry_date > as_of THEN 'Active'
# MAGIC        ELSE 'Expired' END AS policy_status,
# MAGIC   renewal_flag
# MAGIC FROM dated;

# COMMAND ----------

# DBTITLE 1,Create submissions table
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE IDENTIFIER(catalog_name || '.' || schema_name || '.submissions') (
# MAGIC   submission_id STRING COMMENT 'Unique submission identifier',
# MAGIC   policy_id STRING COMMENT 'Policy written from this submission; set only when submission_status = Bound',
# MAGIC   received_date DATE COMMENT 'Date the broker submission was received by underwriting',
# MAGIC   submission_type STRING COMMENT 'New business or Renewal',
# MAGIC   submission_status STRING COMMENT 'Status as of the as-of date: Received (pending), Quoted (pending), Bound, Declined (by the carrier), Not Taken Up (quoted, client placed elsewhere)',
# MAGIC   cedant_name STRING COMMENT 'Name of the insured',
# MAGIC   line_of_business STRING COMMENT 'Specialty line: Marine, Aviation, Construction',
# MAGIC   sub_line STRING COMMENT 'Sub-specialty (class) within the line of business',
# MAGIC   broker_name STRING COMMENT 'Submitting broker',
# MAGIC   underwriter_name STRING COMMENT 'Underwriter who handled the submission',
# MAGIC   quoted_gwp DECIMAL(15,2) COMMENT 'Gross premium quoted in USD; NULL when no quote was issued (Received, Declined)'
# MAGIC )
# MAGIC COMMENT 'Submission funnel for the carrier''s underwriting team. Every policy comes from exactly one Bound submission.';

# COMMAND ----------

# DBTITLE 1,Populate submissions
# MAGIC %sql
# MAGIC INSERT INTO IDENTIFIER(catalog_name || '.' || schema_name || '.submissions')
# MAGIC WITH p AS (
# MAGIC   SELECT * FROM IDENTIFIER(catalog_name || '.' || schema_name || '.policies')
# MAGIC ),
# MAGIC cedant_pool AS (
# MAGIC   SELECT line_of_business, array_sort(collect_set(cedant_name)) AS cedants
# MAGIC   FROM p
# MAGIC   GROUP BY line_of_business
# MAGIC ),
# MAGIC -- One Bound submission per policy, received 15-75 days before inception
# MAGIC bound AS (
# MAGIC   SELECT
# MAGIC     policy_id,
# MAGIC     date_sub(inception_date, 15 + cast(rand(201) * 60 AS INT)) AS received_date,
# MAGIC     CASE WHEN renewal_flag THEN 'Renewal' ELSE 'New' END AS submission_type,
# MAGIC     'Bound' AS submission_status,
# MAGIC     cedant_name,
# MAGIC     line_of_business,
# MAGIC     sub_line,
# MAGIC     broker_name,
# MAGIC     underwriter_name,
# MAGIC     round(gwp * (1 + rand(202) * 0.08), 2) AS quoted_gwp
# MAGIC   FROM p
# MAGIC ),
# MAGIC -- 1-4 further submissions per bound policy (about 2.5 on average) that were not written
# MAGIC nonbound_seed AS (
# MAGIC   SELECT line_of_business, sub_line, broker_name, underwriter_name, 1 + cast(rand(210) * 4 AS INT) AS k
# MAGIC   FROM p
# MAGIC ),
# MAGIC nonbound_rows AS (
# MAGIC   SELECT s.line_of_business, s.sub_line, s.broker_name, s.underwriter_name, explode(sequence(1, s.k)) AS n
# MAGIC   FROM nonbound_seed s
# MAGIC ),
# MAGIC nonbound_draws AS (
# MAGIC   SELECT
# MAGIC     r.*,
# MAGIC     cp.cedants,
# MAGIC     rand(211) AS u_cedant,
# MAGIC     rand(212) AS u_age,
# MAGIC     rand(213) AS u_status,
# MAGIC     rand(214) AS u_type,
# MAGIC     rand(215) AS u_gwp
# MAGIC   FROM nonbound_rows r
# MAGIC   JOIN cedant_pool cp USING (line_of_business)
# MAGIC ),
# MAGIC nonbound AS (
# MAGIC   SELECT
# MAGIC     CAST(NULL AS STRING) AS policy_id,
# MAGIC     date_sub(as_of, cast(u_age * 1460 AS INT)) AS received_date,
# MAGIC     CASE WHEN u_type < 0.4 THEN 'Renewal' ELSE 'New' END AS submission_type,
# MAGIC     -- submissions from the last 45 days can still be pending; older ones are decided
# MAGIC     CASE WHEN date_sub(as_of, cast(u_age * 1460 AS INT)) > date_sub(as_of, 45)
# MAGIC          THEN CASE WHEN u_status < 0.5 THEN 'Received' ELSE 'Quoted' END
# MAGIC          ELSE CASE WHEN u_status < 0.45 THEN 'Declined' ELSE 'Not Taken Up' END
# MAGIC     END AS submission_status,
# MAGIC     element_at(cedants, 1 + cast(u_cedant * size(cedants) AS INT)) AS cedant_name,
# MAGIC     line_of_business,
# MAGIC     sub_line,
# MAGIC     broker_name,
# MAGIC     underwriter_name,
# MAGIC     round(50000 + u_gwp * 4950000, 2) AS quoted_gwp_draw
# MAGIC   FROM nonbound_draws
# MAGIC ),
# MAGIC all_subs AS (
# MAGIC   SELECT policy_id, received_date, submission_type, submission_status, cedant_name, line_of_business, sub_line, broker_name, underwriter_name, quoted_gwp
# MAGIC   FROM bound
# MAGIC   UNION ALL
# MAGIC   SELECT policy_id, received_date, submission_type, submission_status, cedant_name, line_of_business, sub_line, broker_name, underwriter_name,
# MAGIC          CASE WHEN submission_status IN ('Quoted', 'Not Taken Up') THEN quoted_gwp_draw END AS quoted_gwp
# MAGIC   FROM nonbound
# MAGIC )
# MAGIC SELECT
# MAGIC   concat('SUB-', lpad(cast(row_number() OVER (ORDER BY received_date, cedant_name, line_of_business, sub_line, submission_status, policy_id, quoted_gwp, broker_name, underwriter_name) AS STRING), 6, '0')) AS submission_id,
# MAGIC   policy_id,
# MAGIC   received_date,
# MAGIC   submission_type,
# MAGIC   submission_status,
# MAGIC   cedant_name,
# MAGIC   line_of_business,
# MAGIC   sub_line,
# MAGIC   broker_name,
# MAGIC   underwriter_name,
# MAGIC   quoted_gwp
# MAGIC FROM all_subs;

# COMMAND ----------

# DBTITLE 1,Create claims and claim_valuations tables
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE IDENTIFIER(catalog_name || '.' || schema_name || '.claims') (
# MAGIC   claim_id STRING COMMENT 'Unique claim identifier',
# MAGIC   policy_id STRING COMMENT 'Foreign key to policies',
# MAGIC   loss_date DATE COMMENT 'Date the loss event occurred (within the policy period)',
# MAGIC   notification_date DATE COMMENT 'Date the claim was notified to the carrier',
# MAGIC   accident_year INT COMMENT 'Year of the loss date',
# MAGIC   underwriting_year INT COMMENT 'Underwriting year (year of account) of the policy',
# MAGIC   claim_status STRING COMMENT 'Status as of the as-of date: Open, Closed, Reopened',
# MAGIC   incurred_amount DECIMAL(15,2) COMMENT 'Gross incurred to date (paid + case reserve) in USD',
# MAGIC   paid_amount DECIMAL(15,2) COMMENT 'Gross paid to date in USD',
# MAGIC   reserve_amount DECIMAL(15,2) COMMENT 'Outstanding gross case reserve in USD (0 when Closed)',
# MAGIC   ibnr_estimate DECIMAL(15,2) COMMENT 'IBNER / IBNR estimate held against the claim in USD (0 when Closed)',
# MAGIC   ri_recoverable DECIMAL(15,2) COMMENT 'Reinsurance recoverable on incurred: quota share at the policy ceded share plus a 5M xs 2M per-risk excess-of-loss layer on the retained amount, in USD',
# MAGIC   net_incurred DECIMAL(15,2) COMMENT 'Net incurred (incurred - reinsurance recoverable) in USD',
# MAGIC   loss_type STRING COMMENT 'Category of loss event',
# MAGIC   adjuster_name STRING COMMENT 'Loss adjuster assigned',
# MAGIC   severity STRING COMMENT 'Severity by ultimate gross amount: Low < 250K, Medium < 1M, High < 3M, Catastrophic >= 3M'
# MAGIC )
# MAGIC COMMENT 'Claims against the carrier''s policies: gross and net position as of the as-of date. Equals the latest row per claim in claim_valuations.';
# MAGIC
# MAGIC CREATE OR REPLACE TABLE IDENTIFIER(catalog_name || '.' || schema_name || '.claim_valuations') (
# MAGIC   claim_id STRING COMMENT 'Foreign key to claims',
# MAGIC   policy_id STRING COMMENT 'Foreign key to policies',
# MAGIC   valuation_date DATE COMMENT 'Valuation date: each quarter-end from the notification quarter, plus the as-of date',
# MAGIC   accident_year INT COMMENT 'Year of the loss date',
# MAGIC   underwriting_year INT COMMENT 'Underwriting year (year of account) of the policy',
# MAGIC   development_months INT COMMENT 'Months from the start of the accident year to the valuation date (development age)',
# MAGIC   paid_to_date DECIMAL(15,2) COMMENT 'Cumulative gross paid at the valuation date in USD (never decreases)',
# MAGIC   case_reserve DECIMAL(15,2) COMMENT 'Gross case reserve held at the valuation date in USD',
# MAGIC   ibnr_estimate DECIMAL(15,2) COMMENT 'IBNER / IBNR estimate held at the valuation date in USD',
# MAGIC   incurred_to_date DECIMAL(15,2) COMMENT 'Gross incurred at the valuation date (paid_to_date + case_reserve) in USD',
# MAGIC   ri_recoverable_to_date DECIMAL(15,2) COMMENT 'Reinsurance recoverable on incurred at the valuation date in USD',
# MAGIC   net_incurred_to_date DECIMAL(15,2) COMMENT 'Net incurred at the valuation date in USD',
# MAGIC   claim_status_at_valuation STRING COMMENT 'Claim status at the valuation date: Open, Closed, Reopened'
# MAGIC )
# MAGIC COMMENT 'Claim development history for reserve adequacy: one row per claim per quarter-end and at the as-of date. Supports incurred and paid triangles by accident year or underwriting year.';

# COMMAND ----------

# DBTITLE 1,Generate claim development seeds
# MAGIC %sql
# MAGIC -- Staging table so claims and claim_valuations come from the same seeded draws (dropped after use)
# MAGIC CREATE OR REPLACE TABLE IDENTIFIER(catalog_name || '.' || schema_name || '.stg_claims_seed') AS
# MAGIC WITH policy_sample AS (
# MAGIC   SELECT policy_id, line_of_business, inception_date, gwp, retention_ratio, underwriting_year,
# MAGIC          datediff(least(as_of, expiry_date, coalesce(cancellation_date, expiry_date)), inception_date) AS days_on_risk
# MAGIC   FROM IDENTIFIER(catalog_name || '.' || schema_name || '.policies')
# MAGIC   WHERE rand(301) < 0.6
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
# MAGIC raw AS (
# MAGIC   SELECT
# MAGIC     p.*, lt.loss_type, a.adjuster_name,
# MAGIC     rand(303) AS u_loss, rand(304) AS u_notify, rand(305) AS u_ult, rand(306) AS u_settle,
# MAGIC     rand(307) AS u_err, rand(308) AS u_ibnr, rand(309) AS u_reopen, rand(310) AS u_reopen_day
# MAGIC   FROM policy_sample p
# MAGIC   JOIN loss_types lt ON p.line_of_business = lt.line_of_business
# MAGIC   CROSS JOIN adjusters a
# MAGIC   -- rand() is not allowed in JOIN conditions; sample in WHERE instead (0.35 * 0.25 per policy-year),
# MAGIC   -- scaled by the share of the year on risk so recent, partly earned policies get proportionally fewer claims
# MAGIC   WHERE rand(302) < 0.35 * 0.25 * least(1.0, p.days_on_risk / 365.0) AND p.days_on_risk > 0
# MAGIC ),
# MAGIC dated AS (
# MAGIC   SELECT
# MAGIC     *,
# MAGIC     date_add(inception_date, cast(u_loss * days_on_risk AS INT)) AS loss_date
# MAGIC   FROM raw
# MAGIC )
# MAGIC SELECT
# MAGIC   concat('CLM-', lpad(cast(row_number() OVER (ORDER BY loss_date, policy_id, loss_type, adjuster_name, u_ult) AS STRING), 6, '0')) AS claim_id,
# MAGIC   policy_id,
# MAGIC   underwriting_year,
# MAGIC   retention_ratio,
# MAGIC   loss_type,
# MAGIC   adjuster_name,
# MAGIC   loss_date,
# MAGIC   least(as_of, date_add(loss_date, cast(u_notify * 45 AS INT))) AS notification_date,
# MAGIC   -- development parameters: ultimate gross loss, days to settle, initial reserve error (+ = over-reserved), IBNR factor, reopening
# MAGIC   round(gwp * (0.05 + u_ult * 0.8), 2) AS ultimate,
# MAGIC   90 + cast(u_settle * 900 AS INT) AS settle_days,
# MAGIC   (u_err - 0.45) * 0.6 AS dev_err,
# MAGIC   0.05 + u_ibnr * 0.15 AS ibnr_factor,
# MAGIC   CASE WHEN u_reopen < 0.06 THEN 90 + cast(u_settle * 900 AS INT) + 60 + cast(u_reopen_day * 120 AS INT) END AS reopen_day
# MAGIC FROM dated;

# COMMAND ----------

# DBTITLE 1,Populate claim_valuations
# MAGIC %sql
# MAGIC INSERT INTO IDENTIFIER(catalog_name || '.' || schema_name || '.claim_valuations')
# MAGIC WITH s AS (
# MAGIC   SELECT * FROM IDENTIFIER(catalog_name || '.' || schema_name || '.stg_claims_seed')
# MAGIC ),
# MAGIC -- quarter-ends from the notification quarter up to (not including) the as-of date, plus the as-of date itself
# MAGIC quarters AS (
# MAGIC   SELECT s.*, explode(sequence(trunc(s.notification_date, 'QUARTER'), trunc(as_of, 'QUARTER'), INTERVAL 3 MONTH)) AS q_start
# MAGIC   FROM s
# MAGIC ),
# MAGIC val_dates AS (
# MAGIC   SELECT * EXCEPT (q_start), last_day(add_months(q_start, 2)) AS valuation_date
# MAGIC   FROM quarters
# MAGIC   WHERE last_day(add_months(q_start, 2)) < as_of
# MAGIC   UNION ALL
# MAGIC   SELECT *, as_of AS valuation_date FROM s
# MAGIC ),
# MAGIC state AS (
# MAGIC   SELECT
# MAGIC     *,
# MAGIC     datediff(valuation_date, notification_date) AS t,
# MAGIC     datediff(valuation_date, notification_date) >= settle_days AS is_closed,
# MAGIC     reopen_day IS NOT NULL AND datediff(valuation_date, notification_date) >= reopen_day AS is_reopened
# MAGIC   FROM val_dates
# MAGIC ),
# MAGIC -- paid follows an exponential settlement curve reaching the ultimate at settle_days (never decreases);
# MAGIC -- the reserve estimate starts off by dev_err and converges to the ultimate; IBNR decays with age
# MAGIC paid AS (
# MAGIC   SELECT
# MAGIC     *,
# MAGIC     CAST(round(ultimate * least(1.0, (1 - exp(-3.0 * t / settle_days)) / (1 - exp(-3.0))), 2) AS DECIMAL(15,2)) AS paid_to_date
# MAGIC   FROM state
# MAGIC ),
# MAGIC reserved AS (
# MAGIC   SELECT
# MAGIC     *,
# MAGIC     CAST(CASE WHEN is_reopened THEN round(ultimate * 0.10, 2)
# MAGIC               WHEN is_closed THEN 0
# MAGIC               ELSE greatest(0, round(ultimate * (1 + dev_err * (1 - t / settle_days)), 2) - paid_to_date) END AS DECIMAL(15,2)) AS case_reserve,
# MAGIC     CAST(CASE WHEN is_closed AND NOT is_reopened THEN 0
# MAGIC               ELSE round(ultimate * ibnr_factor * exp(-t / 180.0), 2) END AS DECIMAL(15,2)) AS ibnr_estimate
# MAGIC   FROM paid
# MAGIC ),
# MAGIC ri AS (
# MAGIC   SELECT
# MAGIC     *,
# MAGIC     paid_to_date + case_reserve AS incurred_to_date,
# MAGIC     -- quota share at the policy's ceded share, plus a 5M xs 2M per-risk excess-of-loss layer on the retained amount
# MAGIC     CAST(round((paid_to_date + case_reserve) * (1 - retention_ratio)
# MAGIC                + least(greatest((paid_to_date + case_reserve) * retention_ratio - 2000000, 0), 5000000), 2) AS DECIMAL(15,2)) AS ri_recoverable_to_date
# MAGIC   FROM reserved
# MAGIC )
# MAGIC SELECT
# MAGIC   claim_id,
# MAGIC   policy_id,
# MAGIC   valuation_date,
# MAGIC   year(loss_date) AS accident_year,
# MAGIC   underwriting_year,
# MAGIC   cast(ceil(months_between(valuation_date, trunc(loss_date, 'YEAR'))) AS INT) AS development_months,
# MAGIC   paid_to_date,
# MAGIC   case_reserve,
# MAGIC   ibnr_estimate,
# MAGIC   incurred_to_date,
# MAGIC   ri_recoverable_to_date,
# MAGIC   incurred_to_date - ri_recoverable_to_date AS net_incurred_to_date,
# MAGIC   CASE WHEN is_reopened THEN 'Reopened' WHEN is_closed THEN 'Closed' ELSE 'Open' END AS claim_status_at_valuation
# MAGIC FROM ri;

# COMMAND ----------

# DBTITLE 1,Populate claims
# MAGIC %sql
# MAGIC -- Each claim's current position is its valuation at the as-of date, so claims and claim_valuations always agree
# MAGIC INSERT INTO IDENTIFIER(catalog_name || '.' || schema_name || '.claims')
# MAGIC SELECT
# MAGIC   s.claim_id,
# MAGIC   s.policy_id,
# MAGIC   s.loss_date,
# MAGIC   s.notification_date,
# MAGIC   year(s.loss_date) AS accident_year,
# MAGIC   s.underwriting_year,
# MAGIC   v.claim_status_at_valuation AS claim_status,
# MAGIC   v.incurred_to_date AS incurred_amount,
# MAGIC   v.paid_to_date AS paid_amount,
# MAGIC   v.case_reserve AS reserve_amount,
# MAGIC   v.ibnr_estimate,
# MAGIC   v.ri_recoverable_to_date AS ri_recoverable,
# MAGIC   v.net_incurred_to_date AS net_incurred,
# MAGIC   s.loss_type,
# MAGIC   s.adjuster_name,
# MAGIC   CASE WHEN s.ultimate < 250000 THEN 'Low' WHEN s.ultimate < 1000000 THEN 'Medium'
# MAGIC        WHEN s.ultimate < 3000000 THEN 'High' ELSE 'Catastrophic' END AS severity
# MAGIC FROM IDENTIFIER(catalog_name || '.' || schema_name || '.stg_claims_seed') s
# MAGIC JOIN IDENTIFIER(catalog_name || '.' || schema_name || '.claim_valuations') v
# MAGIC   ON v.claim_id = s.claim_id AND v.valuation_date = as_of;
# MAGIC
# MAGIC DROP TABLE IF EXISTS IDENTIFIER(catalog_name || '.' || schema_name || '.stg_claims_seed');

# COMMAND ----------

# DBTITLE 1,Create renewals table
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE IDENTIFIER(catalog_name || '.' || schema_name || '.renewals') (
# MAGIC   renewal_id STRING COMMENT 'Unique renewal identifier',
# MAGIC   policy_id STRING COMMENT 'Foreign key to the expiring policy',
# MAGIC   renewal_date DATE COMMENT 'Renewal date (expiry date of the expiring policy)',
# MAGIC   prior_gwp DECIMAL(15,2) COMMENT 'GWP of the expiring policy in USD',
# MAGIC   quoted_gwp DECIMAL(15,2) COMMENT 'Quoted renewal GWP in USD = prior_gwp x (1 + rate change) x (1 + exposure change)',
# MAGIC   rate_change_pct DECIMAL(5,2) COMMENT 'Risk-adjusted rate change vs the expiring policy, in percent',
# MAGIC   loss_ratio_prior_3yr DECIMAL(5,4) COMMENT 'Loss ratio of the expiring policy (gross incurred / GWP) as a fraction, used as the prior loss experience',
# MAGIC   exposure_change_pct DECIMAL(5,2) COMMENT 'Change in exposure vs the expiring policy, in percent',
# MAGIC   renewal_status STRING COMMENT 'Status as of the as-of date: Quoted (renewal date still ahead), Bound, Declined (by the carrier), Lost to Competitor',
# MAGIC   competing_carrier STRING COMMENT 'Competing market: always set when Lost to Competitor, sometimes when Quoted, otherwise NULL',
# MAGIC   broker_recommendation STRING COMMENT 'Broker recommendation to the client: Renew, Shop, Restructure'
# MAGIC )
# MAGIC COMMENT 'Renewal pipeline for the carrier''s expiring policies (expired, or expiring within 90 days of the as-of date).';

# COMMAND ----------

# DBTITLE 1,Populate renewals
# MAGIC %sql
# MAGIC INSERT INTO IDENTIFIER(catalog_name || '.' || schema_name || '.renewals')
# MAGIC WITH candidates AS (
# MAGIC   SELECT policy_id, expiry_date, gwp
# MAGIC   FROM IDENTIFIER(catalog_name || '.' || schema_name || '.policies')
# MAGIC   WHERE policy_status <> 'Cancelled'
# MAGIC     AND expiry_date <= date_add(as_of, 90)
# MAGIC     AND rand(401) < 0.7
# MAGIC ),
# MAGIC policy_losses AS (
# MAGIC   SELECT policy_id, sum(incurred_amount) AS incurred
# MAGIC   FROM IDENTIFIER(catalog_name || '.' || schema_name || '.claims')
# MAGIC   GROUP BY policy_id
# MAGIC ),
# MAGIC draws AS (
# MAGIC   SELECT
# MAGIC     c.*,
# MAGIC     coalesce(l.incurred, 0) AS incurred,
# MAGIC     rand(402) AS u_exp, rand(403) AS u_rate, rand(404) AS u_lr, rand(405) AS u_status,
# MAGIC     rand(406) AS u_comp_quoted, rand(407) AS u_comp, rand(408) AS u_rec
# MAGIC   FROM candidates c
# MAGIC   LEFT JOIN policy_losses l USING (policy_id)
# MAGIC ),
# MAGIC measures AS (
# MAGIC   SELECT
# MAGIC     *,
# MAGIC     round(-5 + u_exp * 15, 2) AS exposure_change_pct,
# MAGIC     round(-10 + u_rate * 25, 2) AS rate_change_pct,
# MAGIC     -- prior loss experience comes from the policy's actual claims, plus noise (earlier years and IBNR are not in the data)
# MAGIC     round(least(9.9, greatest(0.0, incurred / gwp + (u_lr - 0.5) * 0.4)), 4) AS loss_ratio_prior_3yr
# MAGIC   FROM draws
# MAGIC ),
# MAGIC statused AS (
# MAGIC   SELECT
# MAGIC     *,
# MAGIC     CASE WHEN expiry_date > as_of THEN 'Quoted'
# MAGIC          WHEN loss_ratio_prior_3yr > 0.9 AND u_status < 0.5 THEN 'Declined'
# MAGIC          WHEN u_status < 0.62 THEN 'Bound'
# MAGIC          WHEN u_status < 0.9 THEN 'Lost to Competitor'
# MAGIC          ELSE 'Declined' END AS renewal_status
# MAGIC   FROM measures
# MAGIC )
# MAGIC SELECT
# MAGIC   concat('RNW-', lpad(cast(row_number() OVER (ORDER BY expiry_date, policy_id) AS STRING), 6, '0')) AS renewal_id,
# MAGIC   policy_id,
# MAGIC   expiry_date AS renewal_date,
# MAGIC   gwp AS prior_gwp,
# MAGIC   round(gwp * (1 + rate_change_pct / 100) * (1 + exposure_change_pct / 100), 2) AS quoted_gwp,
# MAGIC   rate_change_pct,
# MAGIC   loss_ratio_prior_3yr,
# MAGIC   exposure_change_pct,
# MAGIC   renewal_status,
# MAGIC   CASE WHEN renewal_status = 'Lost to Competitor' OR (renewal_status = 'Quoted' AND u_comp_quoted < 0.4)
# MAGIC        THEN element_at(array(
# MAGIC          'Lloyds Syndicate 2001', 'Lloyds Syndicate 4472', 'Swiss Re Corporate Solutions',
# MAGIC          'Munich Re Specialty', 'Allianz Global Corporate & Specialty', 'AXA XL',
# MAGIC          'Zurich Insurance Group', 'Berkshire Hathaway Specialty', 'Chubb',
# MAGIC          'Tokio Marine Kiln', 'MS Amlin', 'Beazley'), 1 + cast(u_comp * 12 AS INT))
# MAGIC   END AS competing_carrier,
# MAGIC   CASE WHEN u_rec < 0.5 THEN 'Renew' WHEN u_rec < 0.8 THEN 'Shop' ELSE 'Restructure' END AS broker_recommendation
# MAGIC FROM statused;

# COMMAND ----------

# DBTITLE 1,Create exposures table
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE IDENTIFIER(catalog_name || '.' || schema_name || '.exposures') (
# MAGIC   exposure_id STRING COMMENT 'Unique exposure identifier',
# MAGIC   policy_id STRING COMMENT 'Foreign key to policies',
# MAGIC   asset_name STRING COMMENT 'Name of the insured asset (vessel, aircraft, project)',
# MAGIC   asset_type STRING COMMENT 'Type of asset',
# MAGIC   sum_insured DECIMAL(15,2) COMMENT 'Total sum insured for this asset in USD',
# MAGIC   deductible DECIMAL(15,2) COMMENT 'Deductible amount in USD',
# MAGIC   territory STRING COMMENT 'Primary operating territory or region',
# MAGIC   risk_score DECIMAL(3,1) COMMENT 'Internal underwriting risk score (1.0 = low, 10.0 = high)',
# MAGIC   classification STRING COMMENT 'Classification society or rating (e.g., Lloyds Register, DNV)'
# MAGIC )
# MAGIC COMMENT 'Insured assets behind the carrier''s policies: vessels, aircraft and construction projects.';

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
# MAGIC   SELECT p.policy_id, p.line_of_business, p.cedant_name, p.gwp, a.asset_type, a.territory,
# MAGIC          rand(502) AS u_si, rand(503) AS u_ded, rand(504) AS u_risk, rand(505) AS u_class
# MAGIC   FROM IDENTIFIER(catalog_name || '.' || schema_name || '.policies') p
# MAGIC   JOIN all_assets a ON p.line_of_business = a.line_of_business
# MAGIC   -- rand() is not allowed in JOIN conditions; sample in WHERE instead
# MAGIC   WHERE rand(501) < 0.2
# MAGIC )
# MAGIC SELECT
# MAGIC   concat('EXP-', lpad(cast(row_number() OVER (ORDER BY policy_id, asset_type, territory) AS STRING), 6, '0')) AS exposure_id,
# MAGIC   policy_id,
# MAGIC   concat(asset_type, ' - ', substr(cedant_name, 1, 15)) AS asset_name,
# MAGIC   asset_type,
# MAGIC   round(gwp * (3 + u_si * 20), 2) AS sum_insured,
# MAGIC   round(gwp * (0.01 + u_ded * 0.05), 2) AS deductible,
# MAGIC   territory,
# MAGIC   round(1.0 + u_risk * 9.0, 1) AS risk_score,
# MAGIC   CASE WHEN u_class < 0.25 THEN 'Lloyds Register' WHEN u_class < 0.5 THEN 'DNV'
# MAGIC        WHEN u_class < 0.7 THEN 'Bureau Veritas' WHEN u_class < 0.85 THEN 'ABS'
# MAGIC        ELSE 'ClassNK' END AS classification
# MAGIC FROM policy_exposures;

# COMMAND ----------

# DBTITLE 1,Validate keys and relationships
# MAGIC %sql
# MAGIC -- Fail fast on broken keys: every table joins to policies on policy_id, and claims to claim_valuations on claim_id
# MAGIC WITH p AS (SELECT * FROM IDENTIFIER(catalog_name || '.' || schema_name || '.policies')),
# MAGIC s AS (SELECT * FROM IDENTIFIER(catalog_name || '.' || schema_name || '.submissions')),
# MAGIC c AS (SELECT * FROM IDENTIFIER(catalog_name || '.' || schema_name || '.claims')),
# MAGIC v AS (SELECT * FROM IDENTIFIER(catalog_name || '.' || schema_name || '.claim_valuations')),
# MAGIC r AS (SELECT * FROM IDENTIFIER(catalog_name || '.' || schema_name || '.renewals')),
# MAGIC e AS (SELECT * FROM IDENTIFIER(catalog_name || '.' || schema_name || '.exposures')),
# MAGIC checks AS (
# MAGIC   SELECT
# MAGIC     (SELECT count(*) - count(DISTINCT policy_id) FROM p) AS dup_policy_id,
# MAGIC     (SELECT count(*) - count(DISTINCT submission_id) FROM s) AS dup_submission_id,
# MAGIC     (SELECT count(*) - count(DISTINCT claim_id) FROM c) AS dup_claim_id,
# MAGIC     (SELECT count(*) - count(DISTINCT claim_id, valuation_date) FROM v) AS dup_valuation_key,
# MAGIC     (SELECT count(*) - count(DISTINCT renewal_id) FROM r) AS dup_renewal_id,
# MAGIC     (SELECT count(*) - count(DISTINCT exposure_id) FROM e) AS dup_exposure_id,
# MAGIC     (SELECT count(*) FROM c LEFT ANTI JOIN p USING (policy_id))
# MAGIC       + (SELECT count(*) FROM r LEFT ANTI JOIN p USING (policy_id))
# MAGIC       + (SELECT count(*) FROM e LEFT ANTI JOIN p USING (policy_id))
# MAGIC       + (SELECT count(*) FROM (SELECT * FROM s WHERE policy_id IS NOT NULL) x LEFT ANTI JOIN p USING (policy_id))
# MAGIC       + (SELECT count(*) FROM v LEFT ANTI JOIN c USING (claim_id)) AS orphan_rows,
# MAGIC     (SELECT count(*) FROM p LEFT ANTI JOIN (SELECT policy_id FROM s WHERE submission_status = 'Bound') b USING (policy_id))
# MAGIC       + (SELECT count(*) - count(DISTINCT policy_id) FROM s WHERE submission_status = 'Bound')
# MAGIC       + (SELECT count(*) FROM s WHERE (submission_status = 'Bound') <> (policy_id IS NOT NULL)) AS bound_link_errors
# MAGIC )
# MAGIC SELECT
# MAGIC   *,
# MAGIC   assert_true(dup_policy_id + dup_submission_id + dup_claim_id + dup_valuation_key + dup_renewal_id + dup_exposure_id = 0, 'duplicate keys found') AS keys_unique,
# MAGIC   assert_true(orphan_rows = 0, 'rows reference a missing policy or claim') AS no_orphans,
# MAGIC   assert_true(bound_link_errors = 0, 'every policy must come from exactly one Bound submission') AS bound_one_to_one
# MAGIC FROM checks;

# COMMAND ----------

# DBTITLE 1,Apply table tags
# MAGIC %sql
# MAGIC -- SET TAGS only accepts literal keys/values, so build each statement dynamically from the
# MAGIC -- validated domain_tag_key / domain_tag_line variables and run it with EXECUTE IMMEDIATE.
# MAGIC -- Prerequisite: the governed tag <domain_tag_key> must allow every <domain_tag_line>_<table> value used here.
# MAGIC DECLARE OR REPLACE VARIABLE tag_stmt STRING;
# MAGIC
# MAGIC SET VAR tag_stmt = format_string(
# MAGIC   "ALTER TABLE IDENTIFIER(:tbl) SET TAGS ('%s' = '%s_policies', 'data_type' = 'policies', 'line_of_business' = 'marine,aviation,construction')",
# MAGIC   domain_tag_key, domain_tag_line);
# MAGIC EXECUTE IMMEDIATE tag_stmt USING (catalog_name || '.' || schema_name || '.policies') AS tbl;
# MAGIC
# MAGIC SET VAR tag_stmt = format_string(
# MAGIC   "ALTER TABLE IDENTIFIER(:tbl) SET TAGS ('%s' = '%s_submissions', 'data_type' = 'submissions')",
# MAGIC   domain_tag_key, domain_tag_line);
# MAGIC EXECUTE IMMEDIATE tag_stmt USING (catalog_name || '.' || schema_name || '.submissions') AS tbl;
# MAGIC
# MAGIC SET VAR tag_stmt = format_string(
# MAGIC   "ALTER TABLE IDENTIFIER(:tbl) SET TAGS ('%s' = '%s_claims', 'data_type' = 'claims')",
# MAGIC   domain_tag_key, domain_tag_line);
# MAGIC EXECUTE IMMEDIATE tag_stmt USING (catalog_name || '.' || schema_name || '.claims') AS tbl;
# MAGIC
# MAGIC SET VAR tag_stmt = format_string(
# MAGIC   "ALTER TABLE IDENTIFIER(:tbl) SET TAGS ('%s' = '%s_claim_valuations', 'data_type' = 'claim_valuations')",
# MAGIC   domain_tag_key, domain_tag_line);
# MAGIC EXECUTE IMMEDIATE tag_stmt USING (catalog_name || '.' || schema_name || '.claim_valuations') AS tbl;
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
# MAGIC SELECT 'submissions', count(*) FROM IDENTIFIER(catalog_name || '.' || schema_name || '.submissions')
# MAGIC UNION ALL
# MAGIC SELECT 'claims', count(*) FROM IDENTIFIER(catalog_name || '.' || schema_name || '.claims')
# MAGIC UNION ALL
# MAGIC SELECT 'claim_valuations', count(*) FROM IDENTIFIER(catalog_name || '.' || schema_name || '.claim_valuations')
# MAGIC UNION ALL
# MAGIC SELECT 'renewals', count(*) FROM IDENTIFIER(catalog_name || '.' || schema_name || '.renewals')
# MAGIC UNION ALL
# MAGIC SELECT 'exposures', count(*) FROM IDENTIFIER(catalog_name || '.' || schema_name || '.exposures');