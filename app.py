import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="SME Credit Portfolio Intelligence", page_icon="📊", layout="wide")
st.title("📊 Fintech SME Credit Scoring & Portfolio Intelligence")
st.caption("Explainable scorecard and portfolio monitoring · Synthetic educational dataset")
df=pd.read_csv("data/sme_loans.csv")
numeric=["annual_revenue","monthly_cashflow_volatility_pct","debt_to_revenue","repayment_misses_12m","months_in_business","loan_amount","default_12m"]
for c in numeric: df[c]=pd.to_numeric(df[c],errors="coerce").fillna(0)
df["risk_score"]=100-(df.monthly_cashflow_volatility_pct>25)*20-(df.debt_to_revenue>0.60)*25-(df.repayment_misses_12m>=2)*30-(df.months_in_business<24)*15-(df.annual_revenue<500000)*10
df["risk_score"]=df.risk_score.clip(0,100)
df["risk_band"]=pd.cut(df.risk_score,[-1,49,74,100],labels=["High","Medium","Low"])
st.sidebar.header("Portfolio filters")
industries=st.sidebar.multiselect("Industry",sorted(df.industry.unique()),default=sorted(df.industry.unique()))
statuses=st.sidebar.multiselect("Loan status",sorted(df.loan_status.unique()),default=sorted(df.loan_status.unique()))
bands=st.sidebar.multiselect("Risk band",["High","Medium","Low"],default=["High","Medium","Low"])
d=df[df.industry.isin(industries)&df.loan_status.isin(statuses)&df.risk_band.astype(str).isin(bands)]
a,b,c,e=st.columns(4)
a.metric("Loans",f"{len(d):,}")
b.metric("Portfolio exposure",f"₹{d.loan_amount.sum():,.0f}")
c.metric("Observed defaults",f"{int(d.default_12m.sum()):,}")
e.metric("High-risk accounts",f"{int((d.risk_band=='High').sum()):,}")
left,right=st.columns(2)
with left:
    exp=d.groupby("loan_status",as_index=False).loan_amount.sum()
    st.subheader("Exposure by loan status")
    st.plotly_chart(px.bar(exp,x="loan_status",y="loan_amount",color="loan_status",labels={"loan_status":"Status","loan_amount":"Exposure"}),use_container_width=True)
with right:
    bands_df=d.groupby("risk_band",observed=False,as_index=False).size()
    st.subheader("Loans by heuristic risk band")
    st.plotly_chart(px.pie(bands_df,names="risk_band",values="size",hole=.35),use_container_width=True)
st.subheader("Loan-level monitoring")
st.dataframe(d[["loan_id","industry","annual_revenue","monthly_cashflow_volatility_pct","debt_to_revenue","repayment_misses_12m","months_in_business","loan_amount","loan_status","risk_score","risk_band","default_12m"]].sort_values("risk_score"),use_container_width=True,hide_index=True)
st.download_button("Download filtered portfolio CSV",d.to_csv(index=False).encode(),"filtered_sme_portfolio.csv","text/csv")
with st.expander("Scorecard rules and limitations"):
    st.markdown("Start at 100 points; deduct 20 for cash-flow volatility >25%, 25 for debt/revenue >0.60, 30 for at least two repayment misses, 15 for under 24 months in business, and 10 for annual revenue below ₹500,000. Bands: High 0–49, Medium 50–74, Low 75–100.")
st.warning("This uncalibrated heuristic is not a probability of default, validated credit model, lending recommendation or production underwriting tool. Never use it for real credit decisions. All records are synthetic.")
