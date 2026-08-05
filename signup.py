import streamlit as st
from database import get_connection

def signup_page():

    st.title("📝 VisionDeskAI")
    st.subheader("Sign Up")

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    confirm = st.text_input("Confirm Password", type="password")

    if st.button("Create Account"):

        if password != confirm:
            st.error("Passwords do not match!")

        elif name == "" or email == "" or password == "":
            st.warning("Please fill all fields!")

        else:

            try:

                conn = get_connection()
                cur = conn.cursor()

                cur.execute(
                    """
                    INSERT INTO users(username,email,password)
                    VALUES(%s,%s,%s)
                    """,
                    (name,email,password)
                )

                conn.commit()

                cur.close()
                conn.close()

                st.success("Account Created Successfully!")

            except Exception as e:
                st.error(e)