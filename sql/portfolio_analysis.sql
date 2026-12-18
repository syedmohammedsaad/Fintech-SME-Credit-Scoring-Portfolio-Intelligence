-- Table name: sme_loans
SELECT COUNT(*) AS loan_count, SUM(loan_amount) AS total_exposure,
       ROUND(100.0 * AVG(default_12m), 2) AS observed_default_rate_pct
FROM sme_loans;

SELECT industry, COUNT(*) AS loans, SUM(loan_amount) AS exposure,
       ROUND(100.0 * AVG(default_12m), 2) AS observed_default_rate_pct,
       ROUND(AVG(monthly_cashflow_volatility_pct), 1) AS avg_cashflow_volatility_pct
FROM sme_loans GROUP BY industry ORDER BY exposure DESC;

SELECT loan_status, COUNT(*) AS loans, SUM(loan_amount) AS exposure,
       ROUND(100.0 * AVG(default_12m), 2) AS observed_default_rate_pct
FROM sme_loans GROUP BY loan_status ORDER BY exposure DESC;

-- Example early-warning screen; thresholds are illustrative, not policy.
SELECT loan_id, industry, loan_status, loan_amount, monthly_cashflow_volatility_pct,
       debt_to_revenue, repayment_misses_12m
FROM sme_loans
WHERE repayment_misses_12m >= 2
   OR monthly_cashflow_volatility_pct > 25
   OR debt_to_revenue > 0.60;
