from __future__ import annotations

import streamlit as st

from hospital.state import doctor_departments, list_doctors
from hospital.nav import render_nav
from hospital.ui import load_css


st.set_page_config(
    page_title="Doctors Directory",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="collapsed",
)
load_css()
render_nav("doctors")

st.title("Doctors Directory")
st.caption("Browse doctors and filter by department.")

c1, c2 = st.columns([1, 3])
with c1:
    dept = st.selectbox("Department", doctor_departments())
with c2:
    q = st.text_input("Search", placeholder="name / specialization")

docs = list_doctors(None if dept == "All" else dept)

if q.strip():
    qn = q.strip().lower()
    docs = [
        d
        for d in docs
        if qn in d.full_name.lower()
        or qn in d.specialization.lower()
        or qn in d.department.lower()
    ]

if not docs:
    st.info("No doctors found.")
else:
    cols = st.columns(2)
    for i, d in enumerate(docs):
        with cols[i % 2]:
            st.markdown(f"### {d.full_name}")
            st.write(f"**Department:** {d.department}")
            st.write(f"**Specialization:** {d.specialization}")
            st.write(f"**Consulting fee:** ₹{d.consulting_fee}")
            st.write(f"**Phone:** {d.phone}")
            st.write(f"**Email:** {d.email}")
            st.divider()

