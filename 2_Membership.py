# pages/2_Membership.py
import streamlit as st
from utils import init_session

init_session()

st.title("💳 Become a Member")
st.markdown("👉 Pay **$60/month** to enjoy a **5% discount** on every bill.")

name = st.text_input("Enter your name")
pay = st.checkbox("I confirm I have paid the membership fee ($60/month)")

if st.button("Submit Membership"):
    if not pay:
        st.warning("You must pay the membership fee first.")
    elif name.strip() == "":
        st.warning("Enter your name.")
    elif any(name.strip().lower() == m[0].lower() for m in st.session_state.members):
        st.info("You're already a member.")
    else:
        st.session_state.members.append([name])
        st.success(f"✅ Membership approved for {name}. Enjoy your 5% discount!")
