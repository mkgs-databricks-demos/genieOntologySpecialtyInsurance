-- Ground truth for report R3 (Distribution Manager: submissions funnel and renewals). Pre-registered before the report run.
-- Source tables only (hls_fde_dev.specialty_insurance). Graded columns are named m_*.
-- Quoted = quoted_gwp IS NOT NULL; hit ratio = Bound / quoted; retention excludes Quoted.

-- @turn R3-T01
SELECT line_of_business, COUNT(*) AS m_submissions
FROM hls_fde_dev.specialty_insurance.submissions
WHERE YEAR(received_date) = 2025
GROUP BY line_of_business ORDER BY line_of_business;

-- @turn R3-T02
SELECT line_of_business,
       COUNT_IF(quoted_gwp IS NOT NULL) / COUNT(*) AS m_quote_ratio
FROM hls_fde_dev.specialty_insurance.submissions
WHERE YEAR(received_date) = 2025
GROUP BY line_of_business ORDER BY line_of_business;

-- @turn R3-T03
SELECT line_of_business,
       COUNT_IF(submission_status = 'Bound') / COUNT_IF(quoted_gwp IS NOT NULL) AS m_hit_ratio
FROM hls_fde_dev.specialty_insurance.submissions
WHERE YEAR(received_date) = 2025
GROUP BY line_of_business ORDER BY line_of_business;

-- @turn R3-T04
SELECT underwriter_name,
       COUNT_IF(submission_status = 'Bound') / COUNT_IF(quoted_gwp IS NOT NULL) AS m_hit_ratio
FROM hls_fde_dev.specialty_insurance.submissions
GROUP BY underwriter_name ORDER BY m_hit_ratio DESC LIMIT 1;

-- @turn R3-T05
SELECT renewal_status, COUNT(*) AS m_renewals
FROM hls_fde_dev.specialty_insurance.renewals
GROUP BY renewal_status ORDER BY renewal_status;

-- @turn R3-T06
SELECT p.line_of_business,
       COUNT_IF(r.renewal_status = 'Bound') / COUNT(*) AS m_renewal_retention
FROM hls_fde_dev.specialty_insurance.renewals r
JOIN hls_fde_dev.specialty_insurance.policies p ON r.policy_id = p.policy_id
WHERE r.renewal_status IN ('Bound', 'Declined', 'Lost to Competitor')
GROUP BY p.line_of_business ORDER BY p.line_of_business;

-- @turn R3-T07
SELECT p.line_of_business,
       SUM(r.rate_change_pct * r.prior_gwp) / SUM(r.prior_gwp) AS m_weighted_rate_change
FROM hls_fde_dev.specialty_insurance.renewals r
JOIN hls_fde_dev.specialty_insurance.policies p ON r.policy_id = p.policy_id
GROUP BY p.line_of_business ORDER BY p.line_of_business;

-- @turn R3-T08
SELECT competing_carrier, COUNT(*) AS m_renewals_lost
FROM hls_fde_dev.specialty_insurance.renewals
WHERE renewal_status = 'Lost to Competitor'
GROUP BY competing_carrier ORDER BY m_renewals_lost DESC LIMIT 1;
