
import streamlit as st
import pandas as pd

st.title("Fashion Inventory AI Agent")

data = {
    "Product": ["Jersey", "Hoodie", "T-Shirt", "Shoes"],
    "Stock": [10, 5, 30, 8],
    "Weekly Sales": [20, 15, 5, 12]
}

df = pd.DataFrame(data)

df["Daily Sales"] = df["Weekly Sales"] / 7

df["Days Remaining"] = (
    df["Stock"] / df["Daily Sales"]
).round(1)

def recommendation(row):
    if row["Days Remaining"] < 3:
        return "URGENT REORDER"
    elif row["Days Remaining"] < 7:
        return "LOW STOCK"
    return "STOCK HEALTHY"

df["AI Recommendation"] = df.apply(
    recommendation, axis=1
)

st.subheader("Inventory Dashboard")

st.dataframe(df, use_container_width=True)

st.subheader("Agent Recommendations")

for _, row in df.iterrows():
    if row["AI Recommendation"] != "STOCK HEALTHY":
        st.warning(
            f"{row['Product']}: {row['AI Recommendation']}"
        )
    else:
        st.success(f"{row['Product']}: Stock is healthy")

st.download_button(
    "Download Inventory Report",
    df.to_csv(index=False),
    "inventory.csv"
)
