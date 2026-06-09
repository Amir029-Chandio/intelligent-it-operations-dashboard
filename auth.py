import streamlit as st

def login():
    st.sidebar.title("🔐 Login")

    username = st.sidebar.text_input("Username")
    password = st.sidebar.text_input("Password", type="password")

    if username == "admin" and password == "admin":
        st.session_state["auth"] = True
    else:
        st.session_state["auth"] = False

    return st.session_state.get("auth", False)