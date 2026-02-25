import streamlit as st
import requests

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="MBCET Campus Pass", layout="centered")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

body {
    background-color: #eef2f3;
}

.card {
    background: white;
    padding: 2.5rem;
    border-radius: 15px;
    box-shadow: 0 10px 25px rgba(0,0,0,0.1);
    max-width: 450px;
    margin: auto;
}

.title {
    text-align: center;
    font-size: 26px;
    font-weight: bold;
    color: #2c3e50;
    margin-bottom: 20px;
    border-bottom: 3px solid #3498db;
    padding-bottom: 10px;
}

.stButton>button {
    width: 100%;
    background-color: #3498db;
    color: white;
    border-radius: 8px;
    height: 45px;
    font-weight: bold;
    border: none;
}

.stButton>button:hover {
    background-color: #2980b9;
}

.success-title {
    color: #27ae60;
    text-align: center;
    font-size: 24px;
    font-weight: bold;
}

.footer-text {
    text-align: center;
    font-size: 14px;
    margin-top: 10px;
    color: grey;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "page" not in st.session_state:
    st.session_state.page = "login"

# ==================================================
# ---------------- LOGIN PAGE ----------------
# ==================================================
if st.session_state.page == "login":

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="title">MBCET CAMPUS PASS</div>', unsafe_allow_html=True)

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        if username == "user123" and password == "mbcet1234":
            st.session_state.page = "details"
            st.rerun()
        else:
            st.error("❌ Incorrect username or password")

    st.markdown('<div class="footer-text">Powered by MBCET Digital System</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ==================================================
# ---------------- DETAILS PAGE ----------------
# ==================================================
elif st.session_state.page == "details":

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="title">Pass Details</div>', unsafe_allow_html=True)

    with st.form("pass_form"):

        name = st.text_input("Full Name")
        semester = st.selectbox("Semester",
                                ["Select Semester","S1","S2","S3","S4","S5","S6","S7","S8"])
        student_class = st.text_input("Class (e.g. CS-A)")
        branch = st.text_input("Branch (e.g. CSE)")
        subject = st.text_input("Subject")
        reason = st.text_area("Reason for Pass")

        submitted = st.form_submit_button("Submit Request")

        if submitted:

            # Validation
            if not name or semester == "Select Semester" or not student_class or not branch or not subject or not reason:
                st.warning("⚠ Please fill all details properly.")
            else:

                script_url = "https://script.google.com/macros/s/AKfycbx8YvnRLybbYBUt4txrqoxkHWtNsCZ3GM31K3VNFdaJacC1ZbCfYqR-ETXaoNvBY043/exec"

                data = {
                    "name": name,
                    "semester": semester,
                    "class": student_class,
                    "branch": branch,
                    "subject": subject,
                    "reason": reason
                }

                try:
                    response = requests.post(script_url, json=data)
                    st.session_state.page = "success"
                    st.rerun()
                except:
                    st.error("❌ Submission failed. Check Internet or Script Access.")

    st.markdown('</div>', unsafe_allow_html=True)

# ==================================================
# ---------------- SUCCESS PAGE ----------------
# ==================================================
elif st.session_state.page == "success":

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="success-title">Success!</div>', unsafe_allow_html=True)

    st.write("YOUR RESPONSE HAS BEEN RECORDED FOR APPROVAL.")
    st.write("PLEASE CHECK YOUR WHATSAPP FOR FURTHER DETAILS.")

    if st.button("Back to Login"):
        st.session_state.page = "login"
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)