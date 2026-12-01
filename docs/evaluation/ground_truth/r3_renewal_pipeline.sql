-- Ground truth for report r3_renewal_pipeline: Renewal pipeline review (placement broker)
-- Session 18 (wave 14). Read-only SQL over source tables in hls_fde_dev.specialty_insurance. Written before the Genie run.

-- turn 1 [scalar]: What is our renewal retention rate (share of renewals that were bound)?
SELECT COUNT_IF(renewal_status = 'Bound')/COUNT(renewal_id) AS renewal_retention_rate FROM hls_fde_dev.specialty_insurance.renewals;

-- turn 2 [scalar]: How many renewals were lost to a competitor?
SELECT COUNT(*) AS lost_to_competitor FROM hls_fde_dev.specialty_insurance.renewals WHERE renewal_status = 'Lost to Competitor';

-- turn 3 [top]: Which competing carrier won the most of those lost renewals?
SELECT competing_carrier, COUNT(*) AS lost FROM hls_fde_dev.specialty_insurance.renewals WHERE renewal_status = 'Lost to Competitor' AND competing_carrier IS NOT NULL GROUP BY 1 ORDER BY 2 DESC LIMIT 1;

-- turn 4 [scalar]: What is the premium-weighted average rate change across all renewals?
SELECT SUM(rate_change_pct * prior_gwp)/SUM(prior_gwp) AS weighted_rate_change_pct FROM hls_fde_dev.specialty_insurance.renewals;

-- turn 5 [scalar]: What is the total quoted GWP for bound renewals?
SELECT SUM(quoted_gwp) AS bound_quoted_gwp FROM hls_fde_dev.specialty_insurance.renewals WHERE renewal_status = 'Bound';

-- turn 6 [grouped]: How many renewals carry each broker recommendation?
SELECT broker_recommendation, COUNT(*) AS renewals FROM hls_fde_dev.specialty_insurance.renewals GROUP BY 1 ORDER BY 2 DESC;

-- turn 7 [scalar]: What is the premium renewal retention rate (bound quoted GWP over prior GWP)?
SELECT SUM(CASE WHEN renewal_status = 'Bound' THEN quoted_gwp END)/SUM(prior_gwp) AS premium_renewal_retention_rate FROM hls_fde_dev.specialty_insurance.renewals;

-- turn 8 [grouped]: How many renewals are in each renewal status?
SELECT renewal_status, COUNT(*) AS renewals FROM hls_fde_dev.specialty_insurance.renewals GROUP BY 1 ORDER BY 2 DESC;
