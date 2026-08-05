import streamlit as st
from database import get_connection
from google_auth import google_login

def login_page():

    st.title("🔐 VisionDeskAI")
    st.subheader("Login")
    

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        

        try:
            conn = get_connection()
            cur = conn.cursor()

            cur.execute(
                """
                SELECT * FROM users
                WHERE email=%s AND password=%s
                """,
                (email, password)
            )

            user = cur.fetchone()

            cur.close()
            conn.close()

            if user:
                st.session_state.logged_in = True
                st.session_state.user = user[1]      # username
                st.rerun()
            else:
                st.error("Invalid Email or Password!")

        except Exception as e:
            st.error(e)
    st.markdown("---")

    google_user = google_login()

    if google_user:


        st.session_state.logged_in = True
        st.session_state.user = google_user["name"]

        st.rerun()