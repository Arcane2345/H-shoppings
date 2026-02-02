# pages/3_File a Complaint.py
import streamlit as st
from utils import init_session

init_session()

st.title("📝 File a Complaint")

complaint = st.text_area("Enter your complaint here:")

if st.button("Submit Complaint"):
    if complaint.strip():
        st.session_state.complaints.append(complaint)
        st.success("✅ Complaint submitted.")
        st.experimental_rerun()
    else:
        st.warning("Please enter a valid complaint.")
