
import streamlit as st
import hashlib
import json
import time

st.title("Jersey Authentication System")

if "chain" not in st.session_state:
    st.session_state.chain = []

def generate_hash(data):
    return hashlib.sha256(
        json.dumps(data, sort_keys=True).encode()
    ).hexdigest()

with st.form("jersey"):
    jersey_id = st.text_input("Jersey ID")
    owner = st.text_input("Current Owner")
    event = st.selectbox(
        "Event",
        ["Manufactured", "Quality Checked",
         "Shipped", "Delivered", "Sold"]
    )

    submit = st.form_submit_button("Add Record")

if submit and jersey_id and owner:
    previous_hash = (
        st.session_state.chain[-1]["hash"]
        if st.session_state.chain else "GENESIS"
    )

    block = {
        "jersey_id": jersey_id,
        "owner": owner,
        "event": event,
        "timestamp": time.time(),
        "previous_hash": previous_hash
    }

    block["hash"] = generate_hash(block)

    st.session_state.chain.append(block)
    st.success("Record added successfully!")

if st.button("Verify Authenticity"):
    valid = True
    previous = "GENESIS"

    for block in st.session_state.chain:
        data = {k: v for k, v in block.items() if k != "hash"}

        if block["previous_hash"] != previous:
            valid = False
            break

        if generate_hash(data) != block["hash"]:
            valid = False
            break

        previous = block["hash"]

    if valid:
        st.success("Blockchain records verified!")
    else:
        st.error("Tampering detected!")

st.subheader("Jersey History")

for block in st.session_state.chain:
    st.json(block)
