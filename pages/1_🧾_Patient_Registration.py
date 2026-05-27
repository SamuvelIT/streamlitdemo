from __future__ import annotations

from datetime import date

import streamlit as st

from hospital.state import create_patient, list_patients
from hospital.nav import render_nav
from hospital.ui import load_css
from hospital.utils import is_valid_phone, normalize_spaces


st.set_page_config(
    page_title="Patient Registration",
    page_icon="🧾",
    layout="wide",
    initial_sidebar_state="collapsed",
)
load_css()
render_nav("patients")

st.title("Patient Registration")
st.caption("Register a new patient and view recent registrations.")

with st.form("patient_registration", clear_on_submit=True):
    c1, c2, c3 = st.columns([2, 1, 1])
    with c1:
        full_name = st.text_input("Full name *", placeholder="e.g., Kavya Narayan")
    with c2:
        gender = st.selectbox("Gender *", ["Male", "Female", "Other"])
    with c3:
        dob = st.date_input("Date of birth *", value=date(1995, 1, 1))

    c4, c5 = st.columns(2)
    with c4:
        phone = st.text_input("Phone *", placeholder="e.g., +91 98765 43210")
        blood_group = st.selectbox(
            "Blood group",
            ["", "A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
            index=0,
        )
    with c5:
        email = st.text_input("Email", placeholder="optional")
        address = st.text_area("Address", placeholder="optional", height=80)

    submit = st.form_submit_button("Register patient")

if submit:
    full_name_n = normalize_spaces(full_name)
    phone_n = normalize_spaces(phone)
    if not full_name_n:
        st.error("Full name is required.")
    elif not phone_n or not is_valid_phone(phone_n):
        st.error("Please enter a valid phone number.")
    else:
        p = create_patient(
            full_name=full_name_n,
            gender=gender,
            dob=dob,
            phone=phone_n,
            email=normalize_spaces(email) if email else None,
            blood_group=blood_group or None,
            address=normalize_spaces(address) if address else None,
        )
        st.success(f"Registered patient: {p.full_name} (ID: {p.patient_id})")

st.divider()
st.subheader("Recent patients")

patients = list_patients()
if not patients:
    st.info("No patients registered yet.")
else:
    st.dataframe(
        [
            {
                "Patient ID": p.patient_id,
                "Name": p.full_name,
                "Gender": p.gender,
                "DOB": p.dob.isoformat(),
                "Phone": p.phone,
                "Email": p.email or "",
                "Created": p.created_at.strftime("%Y-%m-%d %H:%M"),
            }
            for p in patients
        ],
        use_container_width=True,
        hide_index=True,
    )

