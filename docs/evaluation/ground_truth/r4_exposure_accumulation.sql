-- Ground truth for report r4_exposure_accumulation: Exposure accumulation review (risk analytics lead)
-- Session 18 (wave 14). Read-only SQL over source tables in hls_fde_dev.specialty_insurance. Written before the Genie run.

-- turn 1 [scalar]: What is the total sum insured across all exposures?
SELECT SUM(sum_insured) AS total_sum_insured FROM hls_fde_dev.specialty_insurance.exposures;

-- turn 2 [top]: Which territory has the largest total sum insured?
SELECT territory, SUM(sum_insured) AS sum_insured FROM hls_fde_dev.specialty_insurance.exposures GROUP BY 1 ORDER BY 2 DESC LIMIT 1;

-- turn 3 [grouped]: What is the average risk score by classification society?
SELECT classification, AVG(risk_score) AS avg_risk_score FROM hls_fde_dev.specialty_insurance.exposures GROUP BY 1 ORDER BY 1;

-- turn 4 [scalar]: How many exposures have a risk score of 7 or higher?
SELECT COUNT(*) AS high_risk_exposures FROM hls_fde_dev.specialty_insurance.exposures WHERE risk_score >= 7;

-- turn 5 [top]: Which asset type carries the highest total deductible?
SELECT asset_type, SUM(deductible) AS deductible FROM hls_fde_dev.specialty_insurance.exposures GROUP BY 1 ORDER BY 2 DESC LIMIT 1;

-- turn 6 [scalar]: How many exposure records are there in total?
SELECT COUNT(*) AS exposure_count FROM hls_fde_dev.specialty_insurance.exposures;

-- turn 7 [scalar]: What is total deductible as a share of total sum insured?
SELECT SUM(deductible)/SUM(sum_insured) AS deductible_to_sum_insured FROM hls_fde_dev.specialty_insurance.exposures;

-- turn 8 [scalar]: What is the average sum insured per exposure?
SELECT AVG(sum_insured) AS avg_sum_insured FROM hls_fde_dev.specialty_insurance.exposures;
