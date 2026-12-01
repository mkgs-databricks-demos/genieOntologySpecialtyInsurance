-- Ground truth for report r2_claims_review: Monthly claims review (claims manager)
-- Session 18 (wave 14). Read-only SQL over source tables in hls_fde_dev.specialty_insurance. Written before the Genie run.

-- turn 1 [scalar]: What is the total incurred loss across all claims?
SELECT SUM(incurred_amount) AS total_incurred FROM hls_fde_dev.specialty_insurance.claims;

-- turn 2 [scalar]: How many claims are currently open?
SELECT COUNT(*) AS open_claims FROM hls_fde_dev.specialty_insurance.claims WHERE claim_status = 'Open';

-- turn 3 [top]: Which loss type has the highest average claim severity?
SELECT loss_type, SUM(incurred_amount)/COUNT(claim_id) AS claim_severity FROM hls_fde_dev.specialty_insurance.claims GROUP BY 1 ORDER BY 2 DESC LIMIT 1;

-- turn 4 [scalar]: What is the overall paid to incurred ratio?
SELECT SUM(paid_amount)/SUM(incurred_amount) AS paid_to_incurred FROM hls_fde_dev.specialty_insurance.claims;

-- turn 5 [scalar]: And the IBNR to case reserve ratio?
SELECT SUM(ibnr_estimate)/SUM(reserve_amount) AS ibnr_to_case_reserve FROM hls_fde_dev.specialty_insurance.claims;

-- turn 6 [scalar]: What is the average reporting lag in days between loss date and notification date?
SELECT AVG(DATEDIFF(notification_date, loss_date)) AS avg_reporting_lag_days FROM hls_fde_dev.specialty_insurance.claims;

-- turn 7 [grouped]: How many claims are there in each severity classification?
SELECT severity, COUNT(*) AS claim_count FROM hls_fde_dev.specialty_insurance.claims GROUP BY 1 ORDER BY 2 DESC;

-- turn 8 [top]: Which adjuster handles the most claims?
SELECT adjuster_name, COUNT(*) AS claim_count FROM hls_fde_dev.specialty_insurance.claims GROUP BY 1 ORDER BY 2 DESC LIMIT 1;
