import streamlit as st
import os
import json
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# ================================
# Streamlit Page Config
# ================================
st.set_page_config(page_title="Doctor Portal", page_icon="👨‍⚕️", layout="centered")

st.markdown("""
    <style>
    .main-title {
        text-align: center;
        font-size: 2rem;
        font-weight: bold;
        color: #4e54c8;
        margin-bottom: 1rem;
    }
    .sub {
        text-align: center;
        color: gray;
        margin-bottom: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<div class='main-title'>👨‍⚕️ Doctor Portal</div>", unsafe_allow_html=True)
st.markdown("<div class='sub'>Review, verify, and send reports to patients.</div>", unsafe_allow_html=True)

# ================================
# Retrieve case_id from URL
# ================================
query_params = st.query_params
case_id = query_params.get("case_id", "")

if not case_id:
    st.error("❌ No case ID provided in the link.")
    st.info("Please open this page from the link in the doctor's email.")
    st.stop()

# ================================
# Load case file
# ================================
CASES_DIR = r"D:\Python\cases"
if not os.path.exists(CASES_DIR):
    os.makedirs(CASES_DIR)

case_path = os.path.join(CASES_DIR, f"{case_id}.json")

if not os.path.exists(case_path):
    st.error("⚠️ Case not found or expired.")
    st.info("Make sure the JSON case file exists in D:\\Python\\cases.")
    st.stop()

try:
    with open(case_path, "r", encoding="utf-8") as f:
        case_data = json.load(f)
except Exception as e:
    st.error(f"⚠️ Failed to load case data: {e}")
    st.stop()

st.success(f"📁 Case loaded successfully: {case_id}")

patient_email = case_data.get("email", "Unknown")
patient_report = case_data.get("report", "")

# ================================
# Display patient report
# ================================
st.subheader("📋 Patient Report")
st.text_area("Report Content", patient_report, height=300)

# ================================
# Doctor Verification Section
# ================================
st.subheader("✅ Doctor Verification Section")
doctor_name = st.text_input("Doctor Name:", "")
verified_diagnosis = st.text_area("Enter Verified Diagnosis / Additional Notes:", "", height=200)

# ================================
# Email Sending Function
# ================================
def send_verified_report_to_patient(patient_email, verified_text, doctor_name):
    sender_email = "selfgeneratingmedicalreport@gmail.com"
    sender_password = "yrpe sqqq jqxr jsti"  # Gmail App Password

    subject = "🩺 Verified Medical Report from Doctor"
    body = f"""
Dear Patient,

Your medical report has been reviewed and verified by the doctor.

👨‍⚕️ Doctor: {doctor_name}

Here is your verified report:

-------------------------
{verified_text}
-------------------------

Best regards,  
Self-Generating Medical Report System
"""

    try:
        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = patient_email
        message["Subject"] = subject
        message.attach(MIMEText(body, "plain"))

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, patient_email, message.as_string())
        server.quit()
        return True
    except Exception as e:
        st.error(f"❌ Email sending failed: {e}")
        return False

# ================================
# Verification Button
# ================================
if st.button("📨 Send Verified Report to Patient"):
    if not verified_diagnosis.strip():
        st.warning("⚠️ Please enter your verified diagnosis before sending.")
    elif not doctor_name.strip():
        st.warning("⚠️ Please enter your name.")
    else:
        verified_text = f"""
🧠 Verified Medical Report
----------------------------
Case ID: {case_id}
Doctor: {doctor_name}

Original Patient Report:
{patient_report}

Doctor's Verified Diagnosis / Notes:
{verified_diagnosis}
"""
        if send_verified_report_to_patient(patient_email, verified_text, doctor_name):
            st.success(f"✅ Verified report sent successfully to {patient_email}")
        else:
            st.error("❌ Could not send the verified report. Please try again.")

# ================================
# Footer
# ================================
st.markdown("---")
st.markdown("<p style='text-align:center; color:gray;'>© 2025 Self-Generating Medical Report System</p>", unsafe_allow_html=True)
