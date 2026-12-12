-- Ground truth for report R1 (Head of Portfolio Management: premium review). Pre-registered before the report run.
-- Source tables only (hls_fde_dev.specialty_insurance). Graded columns are named m_*.

-- @turn R1-T01
SELECT line_of_business, SUM(gwp) AS m_gwp
FROM hls_fde_dev.specialty_insurance.policies
GROUP BY line_of_business ORDER BY m_gwp DESC;

-- @turn R1-T02
SELECT underwriting_year, SUM(gwp) AS m_gwp
FROM hls_fde_dev.specialty_insurance.policies
WHERE line_of_business = 'Marine'
GROUP BY underwriting_year ORDER BY underwriting_year;

-- @turn R1-T03
SELECT underwriting_year, SUM(nwp) AS m_nwp, SUM(nwp) / SUM(gwp) AS m_retention_ratio
FROM hls_fde_dev.specialty_insurance.policies
WHERE line_of_business = 'Marine'
GROUP BY underwriting_year ORDER BY underwriting_year;

-- @turn R1-T04
SELECT writing_entity, SUM(gwp) AS m_gwp
FROM hls_fde_dev.specialty_insurance.policies
WHERE line_of_business = 'Marine' AND underwriting_year = 2025
GROUP BY writing_entity ORDER BY m_gwp DESC LIMIT 1;

-- @turn R1-T05
SELECT line_of_business, SUM(ceded_premium) / SUM(gwp) AS m_ceded_premium_ratio
FROM hls_fde_dev.specialty_insurance.policies
GROUP BY line_of_business ORDER BY line_of_business;

-- @turn R1-T06
SELECT line_of_business, SUM(earned_premium) AS m_earned_premium
FROM hls_fde_dev.specialty_insurance.policies
WHERE underwriting_year = 2025
GROUP BY line_of_business ORDER BY line_of_business;

-- @turn R1-T07
SELECT broker_name, SUM(gwp) AS m_gwp
FROM hls_fde_dev.specialty_insurance.policies
GROUP BY broker_name ORDER BY m_gwp DESC LIMIT 3;

-- @turn R1-T08
SELECT line_of_business, policy_status, COUNT(*) AS m_policy_count
FROM hls_fde_dev.specialty_insurance.policies
GROUP BY line_of_business, policy_status ORDER BY line_of_business, policy_status;
