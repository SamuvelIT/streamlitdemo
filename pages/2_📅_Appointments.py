from __future__ import annotations

from datetime import datetime, time

import streamlit as st

from hospital.state import (
    create_appointment,
    default_schedule_window,
    doctor_departments,
    doctors_by_id,
    list_appointments,
    list_doctors,
    list_patients,
    set_appointment_status,
)
from hospital.nav import render_nav
from hospital.ui import load_css
from hospital.utils import normalize_spaces


st.set_page_config(
    page_title="Appointments",
    page_icon="📅",
    layout="wide",
    initial_sidebar_state="collapsed",
)
load_css()
render_nav("appointments")

st.title("Appointments")
st.caption("Book appointments and manage appointment status.")

patients = list_patients()
docs = list_doctors()
doc_map = doctors_by_id()

tab1, tab2 = st.tabs(["Book appointment", "Schedule"])

with tab1:
    if not patients:
        st.warning("Register at least one patient first (see Patient Registration).")
    else:
        with st.form("book_appointment", clear_on_submit=True):
            c1, c2 = st.columns(2)
            with c1:
                patient_label_to_id = {
                    f"{p.full_name} ({p.patient_id})": p.patient_id for p in patients
                }
                patient_label = st.selectbox("Patient *", list(patient_label_to_id.keys()))
                reason = st.text_input("Reason *", placeholder="e.g., Follow-up consultation")

            with c2:
                dept = st.selectbox("Department", doctor_departments())
                filtered_docs = list_doctors(None if dept == "All" else dept)
                doc_label_to_id = {
                    f"{d.full_name} — {d.department} ({d.specialization})": d.doctor_id
                    for d in filtered_docs
                }
                if not doc_label_to_id:
                    st.warning("No doctors found for this department.")
                    doctor_label = None
                    doctor_id = None
                else:
                    doctor_label = st.selectbox("Doctor *", list(doc_label_to_id.keys()))
                    doctor_id = doc_label_to_id[doctor_label]

            c3, c4 = st.columns(2)
            with c3:
                appt_date = st.date_input("Date *")
            with c4:
                appt_time = st.time_input("Time *", value=time(10, 0))

            submit = st.form_submit_button("Book")

        if submit:
            if not normalize_spaces(reason):
                st.error("Reason is required.")
            elif not doctor_id:
                st.error("Please select a doctor.")
            else:
                scheduled_for = datetime.combine(appt_date, appt_time)
                a = create_appointment(
                    patient_id=patient_label_to_id[patient_label],
                    doctor_id=doctor_id,
                    scheduled_for=scheduled_for,
                    reason=reason,
                )
                d = doc_map.get(a.doctor_id)
                st.success(
                    f"Appointment booked (ID: {a.appointment_id}) with "
                    f"{d.full_name if d else a.doctor_id} at {a.scheduled_for:%Y-%m-%d %H:%M}."
                )

with tab2:
    start_default, end_default = default_schedule_window()

    c1, c2, c3 = st.columns([1, 1, 1])
    with c1:
        start = st.date_input("From", value=start_default.date(), key="sch_from")
    with c2:
        end = st.date_input("To", value=end_default.date(), key="sch_to")
    with c3:
        status = st.selectbox("Status", ["All", "Booked", "Completed", "Cancelled"], index=0)

    start_dt = datetime.combine(start, time(0, 0))
    end_dt = datetime.combine(end, time(23, 59))

    appts = list_appointments(start=start_dt, end=end_dt, status=status)

    if not appts:
        st.info("No appointments in this range.")
    else:
        rows = []
        for a in appts:
            d = doc_map.get(a.doctor_id)
            rows.append(
                {
                    "Appointment ID": a.appointment_id,
                    "When": a.scheduled_for.strftime("%Y-%m-%d %H:%M"),
                    "Patient ID": a.patient_id,
                    "Doctor": d.full_name if d else a.doctor_id,
                    "Department": d.department if d else "",
                    "Status": a.status,
                    "Reason": a.reason,
                }
            )
        st.dataframe(rows, use_container_width=True, hide_index=True)

        st.subheader("Update status")
        appt_id = st.selectbox("Appointment", [a.appointment_id for a in appts])
        new_status = st.selectbox("New status", ["Booked", "Completed", "Cancelled"])
        if st.button("Save status"):
            set_appointment_status(appt_id, new_status)
            st.success("Updated.")
            st.rerun()

