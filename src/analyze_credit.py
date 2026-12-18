from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "sme_loans.csv")
required = {"loan_id", "industry", "annual_revenue", "monthly_cashflow_volatility_pct",
            "debt_to_revenue", "repayment_misses_12m", "months_in_business",
            "loan_amount", "loan_status", "default_12m"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing columns: {sorted(missing)}")
if df.loan_id.duplicated().any():
    raise ValueError("Duplicate loan_id values")
numeric = ["annual_revenue", "monthly_cashflow_volatility_pct", "debt_to_revenue",
           "repayment_misses_12m", "months_in_business", "loan_amount", "default_12m"]
if (df[numeric] < 0).any().any():
    raise ValueError("Numeric inputs must be non-negative")

# Transparent points-based heuristic. Higher score means stronger profile; not calibrated PD.
score = pd.Series(100, index=df.index, dtype=float)
score -= (df.monthly_cashflow_volatility_pct > 25) * 20
score -= (df.debt_to_revenue > 0.60) * 25
score -= (df.repayment_misses_12m >= 2) * 30
score -= (df.months_in_business < 24) * 15
score -= (df.annual_revenue < 500000) * 10
df["heuristic_score"] = score.clip(0, 100).astype(int)
df["risk_band"] = pd.cut(df.heuristic_score, bins=[-1, 49, 74, 100],
                         labels=["High", "Medium", "Low"])
portfolio = pd.DataFrame([{
    "loans": len(df), "total_exposure": df.loan_amount.sum(),
    "high_risk_loans": int((df.risk_band == "High").sum()),
    "high_risk_exposure": df.loc[df.risk_band == "High", "loan_amount"].sum(),
    "observed_default_rate_pct": round(100 * df.default_12m.mean(), 2),
    "high_risk_share_pct": round(100 * (df.risk_band == "High").mean(), 2)
}])
industry = df.groupby("industry", as_index=False, observed=True).agg(
    loans=("loan_id", "count"), exposure=("loan_amount", "sum"),
    observed_default_rate=("default_12m", "mean"), avg_score=("heuristic_score", "mean"))
industry["observed_default_rate_pct"] = (100 * industry.pop("observed_default_rate")).round(2)
industry["avg_score"] = industry.avg_score.round(1)
out = ROOT / "outputs"
out.mkdir(exist_ok=True)
portfolio.to_csv(out / "portfolio_kpis.csv", index=False)
industry.to_csv(out / "industry_risk_summary.csv", index=False)
df.sort_values(["risk_band", "heuristic_score"]).to_csv(out / "loan_risk_monitor.csv", index=False)
print(portfolio.to_string(index=False))
print(f"\nWrote 3 output files to {out}")
