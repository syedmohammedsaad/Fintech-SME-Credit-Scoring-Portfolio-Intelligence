# Fintech SME Credit Scoring & Portfolio Intelligence

An explainable credit-risk analytics case study for small-business lending. It combines cash-flow and repayment indicators into a transparent scorecard, then monitors portfolio risk segments and early-warning signals.

## Business questions
- Which applicants show stronger or weaker repayment capacity?
- How do leverage, cash-flow volatility, and repayment history relate to observed default labels?
- What share of the illustrative portfolio is high risk?
- Which active accounts warrant early review?

## Project structure
- `data/sme_loans.csv` — illustrative synthetic applicant and loan data.
- `src/analyze_credit.py` — scorecard, segment metrics, and monitoring outputs.
- `sql/portfolio_analysis.sql` — SQL portfolio queries.
- `docs/data-dictionary.md` — feature and metric definitions.
- `docs/model-governance.md` — intended use, limitations, and fairness safeguards.

## Run
```bash
python -m pip install -r requirements.txt
python src/analyze_credit.py
```
Outputs are saved to `outputs/`.

## Important
All records are synthetic. The scorecard is a transparent educational heuristic, not a validated credit model, lending recommendation, or production underwriting tool. It must not be used to make real credit decisions. Real lending requires legal, regulatory, fairness, privacy, model-risk, and adverse-action review.
