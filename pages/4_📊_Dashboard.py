from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from hospital.state import appointments_df, doctors_by_id, patients_df
from hospital.nav import render_nav
from hospital.ui import load_css


st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)
load_css()
render_nav("dashboard")

st.title("Dashboard")
st.caption("Basic KPIs and simple trends (session-state demo data).")

df_p = patients_df()
df_a = appointments_df()
doc_map = doctors_by_id()

total_patients = int(df_p.shape[0])
total_appts = int(df_a.shape[0])
booked = int((df_a["status"] == "Booked").sum()) if "status" in df_a else 0
completed = int((df_a["status"] == "Completed").sum()) if "status" in df_a else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Patients", total_patients)
c2.metric("Appointments", total_appts)
c3.metric("Booked", booked)
c4.metric("Completed", completed)

st.divider()

left, right = st.columns([2, 1])

with left:
    st.subheader("Appointments over time")
    if df_a.empty:
        st.info("No appointments yet.")
    else:
        df = df_a.copy()
        df["date"] = pd.to_datetime(df["scheduled_for"]).dt.date
        trend = df.groupby(["date", "status"]).size().reset_index(name="count")
        fig = px.bar(trend, x="date", y="count", color="status", barmode="stack")
        st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("By department")
    if df_a.empty:
        st.info("No appointments yet.")
    else:
        df = df_a.copy()
        df["department"] = df["doctor_id"].map(
            lambda did: doc_map[did].department if did in doc_map else "Unknown"
        )
        dept = df.groupby("department").size().reset_index(name="appointments")
        fig = px.pie(dept, values="appointments", names="department")
        st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("Export (CSV)")

ec1, ec2 = st.columns(2)
with ec1:
    st.download_button(
        "Download patients.csv",
        data=df_p.to_csv(index=False).encode("utf-8"),
        file_name="patients.csv",
        mime="text/csv",
        disabled=df_p.empty,
    )
with ec2:
    st.download_button(
        "Download appointments.csv",
        data=df_a.to_csv(index=False).encode("utf-8"),
        file_name="appointments.csv",
        mime="text/csv",
        disabled=df_a.empty,
    )

