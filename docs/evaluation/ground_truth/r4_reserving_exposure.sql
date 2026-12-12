-- Ground truth for report R4 (Reserving Actuary and Exposure Manager). Pre-registered before the report run.
-- Source tables only (hls_fde_dev.specialty_insurance). Graded columns are named m_*.
-- "Current" claim amounts come from claims (equal to the latest claim_valuations row per claim).
-- Development figures come from claim_valuations (cumulative snapshots, aggregated at one development age).

-- @turn R4-T01
SELECT accident_year, SUM(paid_amount) AS m_paid, SUM(reserve_amount) AS m_case_reserve,
       SUM(ibnr_estimate) AS m_ibnr
FROM hls_fde_dev.specialty_insurance.claims
GROUP BY accident_year ORDER BY accident_year;

-- @turn R4-T02
SELECT accident_year, SUM(paid_amount) / SUM(incurred_amount) AS m_paid_to_incurred
FROM hls_fde_dev.specialty_insurance.claims
GROUP BY accident_year ORDER BY accident_year;

-- @turn R4-T03
SELECT development_months, SUM(incurred_to_date) AS m_incurred_to_date
FROM hls_fde_dev.specialty_insurance.claim_valuations
WHERE accident_year = 2023 AND development_months IN (12, 24, 36)
GROUP BY development_months ORDER BY development_months;

-- @turn R4-T04
WITH t AS (
  SELECT accident_year,
         SUM(CASE WHEN development_months = 12 THEN incurred_to_date END) AS i12,
         SUM(CASE WHEN development_months = 24 THEN incurred_to_date END) AS i24
  FROM hls_fde_dev.specialty_insurance.claim_valuations
  WHERE development_months IN (12, 24)
  GROUP BY accident_year)
SELECT accident_year, i24 / i12 AS m_ata_12_24
FROM t WHERE i12 IS NOT NULL AND i24 IS NOT NULL
ORDER BY accident_year;

-- @turn R4-T05
SELECT e.asset_type, SUM(e.sum_insured) AS m_sum_insured
FROM hls_fde_dev.specialty_insurance.exposures e
JOIN hls_fde_dev.specialty_insurance.policies p ON e.policy_id = p.policy_id
WHERE p.line_of_business = 'Marine'
GROUP BY e.asset_type ORDER BY m_sum_insured DESC;

-- @turn R4-T06
SELECT territory, SUM(sum_insured) AS m_sum_insured
FROM hls_fde_dev.specialty_insurance.exposures
GROUP BY territory ORDER BY m_sum_insured DESC LIMIT 1;

-- @turn R4-T07
SELECT p.line_of_business, AVG(e.risk_score) AS m_avg_risk_score
FROM hls_fde_dev.specialty_insurance.exposures e
JOIN hls_fde_dev.specialty_insurance.policies p ON e.policy_id = p.policy_id
GROUP BY p.line_of_business ORDER BY p.line_of_business;

-- @turn R4-T08
SELECT COUNT(*) AS m_claim_count, SUM(net_incurred) AS m_net_incurred
FROM hls_fde_dev.specialty_insurance.claims
WHERE severity = 'Catastrophic';
