-- Ground truth for report R2 (Chief Underwriting Officer: profitability). Pre-registered before the report run.
-- Source tables only (hls_fde_dev.specialty_insurance). Graded columns are named m_*.
-- Claims and earned premium are aggregated separately, then divided (no fan-out).

-- @turn R2-T01
WITH c AS (
  SELECT p.line_of_business, SUM(c.incurred_amount) AS inc
  FROM hls_fde_dev.specialty_insurance.claims c
  JOIN hls_fde_dev.specialty_insurance.policies p ON c.policy_id = p.policy_id
  GROUP BY p.line_of_business),
e AS (
  SELECT line_of_business, SUM(earned_premium) AS ep
  FROM hls_fde_dev.specialty_insurance.policies GROUP BY line_of_business)
SELECT e.line_of_business, COALESCE(c.inc, 0) / e.ep AS m_gross_loss_ratio
FROM e LEFT JOIN c ON e.line_of_business = c.line_of_business
ORDER BY e.line_of_business;

-- @turn R2-T02
WITH c AS (
  SELECT underwriting_year, SUM(incurred_amount) AS inc
  FROM hls_fde_dev.specialty_insurance.claims GROUP BY underwriting_year),
e AS (
  SELECT underwriting_year, SUM(earned_premium) AS ep
  FROM hls_fde_dev.specialty_insurance.policies GROUP BY underwriting_year)
SELECT e.underwriting_year, COALESCE(c.inc, 0) / e.ep AS m_gross_loss_ratio
FROM e LEFT JOIN c ON e.underwriting_year = c.underwriting_year
ORDER BY e.underwriting_year;

-- @turn R2-T03
SELECT line_of_business,
       SUM(brokerage_commission + other_uw_expenses) / SUM(earned_premium) AS m_expense_ratio
FROM hls_fde_dev.specialty_insurance.policies
GROUP BY line_of_business ORDER BY line_of_business;

-- @turn R2-T04
WITH c AS (
  SELECT p.line_of_business, SUM(c.incurred_amount) AS inc
  FROM hls_fde_dev.specialty_insurance.claims c
  JOIN hls_fde_dev.specialty_insurance.policies p ON c.policy_id = p.policy_id
  GROUP BY p.line_of_business),
e AS (
  SELECT line_of_business, SUM(earned_premium) AS ep,
         SUM(brokerage_commission + other_uw_expenses) AS exp
  FROM hls_fde_dev.specialty_insurance.policies GROUP BY line_of_business)
SELECT e.line_of_business, (COALESCE(c.inc, 0) + e.exp) / e.ep AS m_combined_ratio
FROM e LEFT JOIN c ON e.line_of_business = c.line_of_business
ORDER BY e.line_of_business;

-- @turn R2-T05
WITH c AS (
  SELECT p.line_of_business, SUM(c.net_incurred) AS ninc
  FROM hls_fde_dev.specialty_insurance.claims c
  JOIN hls_fde_dev.specialty_insurance.policies p ON c.policy_id = p.policy_id
  GROUP BY p.line_of_business),
e AS (
  SELECT line_of_business, SUM(earned_premium * retention_ratio) AS nep
  FROM hls_fde_dev.specialty_insurance.policies GROUP BY line_of_business)
SELECT e.line_of_business, COALESCE(c.ninc, 0) / e.nep AS m_net_loss_ratio
FROM e LEFT JOIN c ON e.line_of_business = c.line_of_business
ORDER BY e.line_of_business;

-- @turn R2-T06
SELECT loss_type, SUM(incurred_amount) AS m_incurred
FROM hls_fde_dev.specialty_insurance.claims
GROUP BY loss_type ORDER BY m_incurred DESC LIMIT 1;

-- @turn R2-T07
SELECT p.line_of_business, COUNT(*) AS m_open_claims
FROM hls_fde_dev.specialty_insurance.claims c
JOIN hls_fde_dev.specialty_insurance.policies p ON c.policy_id = p.policy_id
WHERE c.claim_status IN ('Open', 'Reopened')
GROUP BY p.line_of_business ORDER BY p.line_of_business;

-- @turn R2-T08
SELECT c.claim_id, p.line_of_business, c.loss_type, c.incurred_amount AS m_incurred
FROM hls_fde_dev.specialty_insurance.claims c
JOIN hls_fde_dev.specialty_insurance.policies p ON c.policy_id = p.policy_id
ORDER BY c.incurred_amount DESC LIMIT 5;
