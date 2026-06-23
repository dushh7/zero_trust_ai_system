# app.py

import streamlit as st

from auth.auth import register_user, login_user
from messaging.message_handler import MessageHandler
from database.db import init_db

# =========================
# SAFE SYSTEM INIT
# =========================
init_db()

st.set_page_config(page_title="Zero Trust AI System", layout="wide")

handler = MessageHandler()

# =========================
# SESSION STATE
# =========================
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = None


# =========================
# AUTH PAGE
# =========================
def auth_page():

    st.title("🔐 Zero Trust AI Secure System")

    option = st.radio("Choose Action", ["Login", "Register"])

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if option == "Register":
        if st.button("Create Account"):

            if not username or not password:
                st.error("Username and password cannot be empty")
                return

            success, msg = register_user(username, password)

            if success:
                st.success(msg)
            else:
                st.error(msg)

    if option == "Login":
        if st.button("Login"):

            if not username or not password:
                st.error("Username and password cannot be empty")
                return

            success, msg = login_user(username, password)

            if success:
                st.session_state.logged_in = True
                st.session_state.user = username
                st.success(msg)
                st.rerun()
            else:
                st.error(msg)


# =========================
# DASHBOARD
# =========================
def dashboard():

    st.title(f"💬 Welcome {st.session_state.user}")

    menu = st.sidebar.selectbox("Menu", ["Send Message", "Inbox", "Logout"])

    # =========================
    # SEND MESSAGE
    # =========================
    if menu == "Send Message":

        st.subheader("📤 Send Secure Message")

        receiver = st.text_input("Receiver")
        message = st.text_area("Message")

        if st.button("Send"):

            if not receiver or not message:
                st.error("Receiver and message cannot be empty")
                return

            result = handler.send_message(
                sender=st.session_state.user,
                receiver=receiver,
                message=message
            )

            # =========================
            # SAFE RESPONSE HANDLING
            # =========================
            if result.get("status") == "success":

                st.success("Message Sent Successfully ✅")

                st.write("🔍 AI Risk Level:", result.get("risk_level"))
                st.write("📊 Risk Score:", result.get("risk_score"))

            else:
                st.error(result.get("error", "Unknown error occurred"))

    # =========================
    # INBOX
    # =========================
    elif menu == "Inbox":

        st.subheader("📥 Your Inbox")

        messages = handler.get_messages(st.session_state.user)

        if not messages:
            st.info("No messages yet")
        else:
            for msg in messages:
                st.markdown("---")
                st.write("From:", msg.get("sender"))
                st.write("Message:", msg.get("message"))
                st.write("Risk:", msg.get("risk_level"))
                st.write("Time:", msg.get("timestamp"))

    # =========================
    # LOGOUT
    # =========================
    elif menu == "Logout":
        st.session_state.logged_in = False
        st.session_state.user = None
        st.success("Logged out successfully")
        st.rerun()


# =========================
# MAIN FLOW
# =========================
if not st.session_state.logged_in:
    auth_page()
else:
    dashboard()