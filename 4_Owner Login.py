# pages/4_Owner Login.py
import streamlit as st
import pandas as pd
from utils import init_session

init_session()

OWNER_USERNAME = "Owner@1234"
OWNER_PASSWORD = "admin@12#"

if not st.session_state.owner_logged_in:
    st.title("👑 Owner Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if username == OWNER_USERNAME and password == OWNER_PASSWORD:
            st.session_state.owner_logged_in = True
            st.rerun()
        else:
            st.error("Invalid credentials.")
else:
    st.title("🏪 Owner Dashboard")

    if st.button("🚪 Logout"):
        st.session_state.owner_logged_in = False
        st.rerun()

    st.subheader("📋 Registered Members")
    if st.session_state.members:
        st.table(pd.DataFrame(st.session_state.members, columns=["Member Name"]))
    else:
        st.info("No members yet.")

    st.subheader("💬 Complaints")
    if st.session_state.complaints:
        for c in st.session_state.complaints:
            st.write(f"- {c}")
    else:
        st.info("No complaints.")

    st.subheader("💰 Transactions")
    if st.session_state.transactions:
        df = pd.DataFrame(st.session_state.transactions, columns=["Buyer", "Date", "Items", "Subtotal", "Discount", "Total"])
        st.dataframe(df)
    else:
        st.info("No transactions yet.")
