# Data dictionary

All records are synthetic; currency units are illustrative and unspecified.

| Field | Meaning |
|---|---|
| loan_id | Synthetic loan identifier |
| industry | SME industry category |
| annual_revenue | Annual business revenue |
| monthly_cashflow_volatility_pct | Illustrative monthly cash-flow volatility |
| debt_to_revenue | Debt divided by annual revenue |
| repayment_misses_12m | Missed repayments in the prior 12 months |
| months_in_business | Business operating history |
| loan_amount | Illustrative loan exposure |
| loan_status | Current, Delinquent, or Default |
| default_12m | Synthetic observed 12-month default outcome (0/1) |

## Scorecard
Start at 100 points and deduct:
- 20 for cash-flow volatility above 25%.
- 25 for debt-to-revenue above 0.60.
- 30 for at least two missed repayments.
- 15 for fewer than 24 months in business.
- 10 for annual revenue below 500,000.

Bands: High 0–49, Medium 50–74, Low 75–100. Higher score means a stronger profile. This is a deliberately simple, uncalibrated heuristic.
