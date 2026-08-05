import streamlit as st
from login import login_page
from signup import signup_page
from dashboard import dashboard_page

st.set_page_config(
    page_title="VisionDeskAI",
    page_icon="🛡️",
    layout="centered"
)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user" not in st.session_state:
    st.session_state.user = ""

if st.session_state.logged_in:
    dashboard_page()

else:

    page = st.sidebar.radio(
        "Navigation",
        ["Login", "Sign Up"]
    )

    if page == "Login":
        login_page()

    else:
        signup_page()