
import streamlit as st
import pandas as pd
import numpy as np

st.title("Digital Payment Fraud Detection")

n = st.slider(
    "Number of Transactions", 100, 2000, 500
)

rng = np.random.default_rng(42)

data = pd.DataFrame({
    "Amount": rng.integers(100, 50000, n),
    "Hour": rng.integers(0, 24, n),
    "New Device": rng.integers(0, 2, n),
    "Transactions": rng.integers(1, 10, n)
})

def calculate_risk(row):
    score = 0

    if row["Amount"] > 20000:
        score += 2

    if row["Hour"] < 5:
        score += 1

    if row["New Device"] == 1:
        score += 2

    if row["Transactions"] >= 7:
        score += 2

    return score

data["Risk Score"] = data.apply(
    calculate_risk, axis=1
)

threshold = st.slider(
    "Fraud Risk Threshold", 1, 7, 3
)

data["Status"] = np.where(
    data["Risk Score"] >= threshold,
    "REVIEW",
    "NORMAL"
)

st.metric(
    "Suspicious Transactions",
    int((data["Status"] == "REVIEW").sum())
)

st.bar_chart(data["Status"].value_counts())

st.dataframe(
    data.sort_values("Risk Score", ascending=False)
)

st.download_button(
    "Download Transaction Report",
    data.to_csv(index=False),
    "fraud_report.csv"
)
