-- Ground truth for report r1_underwriting_portfolio: Underwriting portfolio review (head of underwriting)
-- Session 18 (wave 14). Read-only SQL over source tables in hls_fde_dev.specialty_insurance. Written before the Genie run.

-- turn 1 [scalar]: What is the total gross written premium across all policies?
SELECT SUM(gwp) AS total_gwp FROM hls_fde_dev.specialty_insurance.policies;

-- turn 2 [grouped]: Break that down by line of business.
SELECT line_of_business, SUM(gwp) AS gwp FROM hls_fde_dev.specialty_insurance.policies GROUP BY 1 ORDER BY 2 DESC;

-- turn 3 [top]: Which line of business has the highest net written premium?
SELECT line_of_business, SUM(nwp) AS nwp FROM hls_fde_dev.specialty_insurance.policies GROUP BY 1 ORDER BY 2 DESC LIMIT 1;

-- turn 4 [grouped]: What is the ceded premium ratio for each line of business?
SELECT line_of_business, SUM(ceded_premium)/SUM(gwp) AS ceded_premium_ratio FROM hls_fde_dev.specialty_insurance.policies GROUP BY 1 ORDER BY 1;

-- turn 5 [scalar_any]: How many policies are currently active?
SELECT COUNT(*) AS active_policy_rows, COUNT(DISTINCT policy_id) AS active_distinct_policy_ids FROM hls_fde_dev.specialty_insurance.policies WHERE policy_status = 'Active';

-- turn 6 [grouped]: Who are the top 3 brokers by gross written premium?
SELECT broker_name, SUM(gwp) AS gwp FROM hls_fde_dev.specialty_insurance.policies GROUP BY 1 ORDER BY 2 DESC LIMIT 3;

-- turn 7 [grouped]: Show gross written premium by underwriting year (inception year).
SELECT YEAR(inception_date) AS underwriting_year, SUM(gwp) AS gwp FROM hls_fde_dev.specialty_insurance.policies GROUP BY 1 ORDER BY 1;

-- turn 8 [top]: Which carrier has written the most gross premium?
SELECT carrier_name, SUM(gwp) AS gwp FROM hls_fde_dev.specialty_insurance.policies GROUP BY 1 ORDER BY 2 DESC LIMIT 1;
