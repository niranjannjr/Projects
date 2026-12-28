
import streamlit as st
import hashlib
import json
import time

st.title("Campus Crowdfunding Platform")

if "records" not in st.session_state:
    st.session_state.records = []

with st.form("donation"):
    campaign = st.text_input("Campaign Name")
    amount = st.number_input(
        "Contribution Amount (₹)", min_value=1
    )
    donor = st.text_input("Private Donor ID")

    submit = st.form_submit_button("Contribute")

if submit and campaign and donor:
    previous = (
        st.session_state.records[-1]["hash"]
        if st.session_state.records else "GENESIS"
    )

    record = {
        "campaign": campaign,
        "amount": amount,
        "donor": donor,
        "timestamp": time.time(),
        "previous_hash": previous
    }

    record["hash"] = hashlib.sha256(
        json.dumps(record, sort_keys=True).encode()
    ).hexdigest()

    st.session_state.records.append(record)

    st.success("Contribution recorded!")

st.subheader("Public Campaign Summary")

totals = {}

for record in st.session_state.records:
    name = record["campaign"]
    totals[name] = totals.get(name, 0) + record["amount"]

for campaign, total in totals.items():
    st.metric(campaign, f"₹{total:,.0f}")

st.caption("Donor identities are not displayed publicly.")

with st.expander("Private Admin Records"):
    st.json(st.session_state.records)
