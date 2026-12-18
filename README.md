# Fintech SME Credit Scoring & Portfolio Intelligence

An explainable credit-risk analytics case study for small-business lending. It combines cash-flow and repayment indicators into a transparent scorecard, then monitors portfolio risk segments and early-warning signals.

## Business questions
- Which applicants show stronger or weaker repayment capacity?
- How do leverage, cash-flow volatility, and repayment history relate to observed default labels?
- What share of the illustrative portfolio is high risk?
- Which active accounts warrant early review?

## Visual overview

### Explainable scorecard workflow
```mermaid
flowchart TD
 A[Synthetic SME financial and repayment data] --> B[Validate input features]
 B --> C[Apply transparent points-based heuristic]
 C --> D[Assign High, Medium or Low band]
 D --> E[Summarise exposure and observed outcomes]
 E --> F[Early-warning review queue]
 F --> G[Human review only]
```

### Observed loan outcomes in the sample
```mermaid
pie showData
 title Synthetic loan outcome labels
 "Current" : 13
 "Delinquent" : 3
 "Default" : 4
```

### Portfolio exposure by loan status
```mermaid
xychart-beta
 title "Loan exposure by status"
 x-axis ["Current","Delinquent","Default"]
 y-axis "Exposure units" 0 --> 2500000
 bar [2630000,440000,580000]
```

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

## Interactive Streamlit dashboard

[![Deploy on Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/deploy?repository=https%3A%2F%2Fgithub.com%2Fsyedmohammedsaad%2FFintech-SME-Credit-Scoring-Portfolio-Intelligence&branch=main&mainModule=app.py)

The interactive dashboard is defined in `app.py`. To publish it, open the **Deploy on Streamlit** link, sign in to Streamlit Community Cloud with GitHub, select this repository, keep branch `main` and app file `app.py`, then deploy. Streamlit will provide the permanent public app URL after the deployment completes.

**Live demo:** Pending first-time Streamlit Community Cloud deployment. The repository and app are ready; the live URL will be added here after Streamlit completes deployment.

**Run locally**
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```
