# utils.py
import streamlit as st

def init_session():
    if "members" not in st.session_state:
        st.session_state.members = []

    if "complaints" not in st.session_state:
        st.session_state.complaints = []

    if "transactions" not in st.session_state:
        st.session_state.transactions = []

    if "owner_logged_in" not in st.session_state:
        st.session_state.owner_logged_in = False
