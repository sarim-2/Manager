import streamlit as st

if "data" not in st.session_state:
    st.session_state.data = {}

st.title("Store and Check Gmail & Password")

action = st.selectbox("Select action", ["Store credentials", "Check password"])

if action == "Store credentials":
    key = st.text_input("Enter key")
    gmail = st.text_input("Enter Gmail")
    password = st.text_input("Enter password", type="password")

    if st.button("Save"):
        if key and gmail and password:
            st.session_state.data[key] = {
                "gmail": gmail,
                "password": password
            }
            st.success("Credentials saved")
        else:
            st.error("All fields are required")

elif action == "Check password":
    check_key = st.text_input("Enter key to check")

    if st.button("Check"):
        if check_key in st.session_state.data:
            st.write("Gmail:", st.session_state.data[check_key]["gmail"])
            st.write("Password:", st.session_state.data[check_key]["password"])
        else:
            st.error("Key not found")
