from __future__ import annotations

from dataclasses import asdict
from datetime import date, datetime, time, timedelta
from typing import Dict, List, Optional, Tuple

import pandas as pd
import streamlit as st

from hospital.models import Appointment, Doctor, Patient
from hospital.utils import new_id, normalize_spaces, now


_KEY = "hospital_demo_store_v1"


def _store() -> Dict:
    if _KEY not in st.session_state:
        st.session_state[_KEY] = {
            "patients": {},  # patient_id -> Patient (as dict)
            "doctors": {},  # doctor_id -> Doctor (as dict)
            "appointments": {},  # appointment_id -> Appointment (as dict)
        }
    return st.session_state[_KEY]


def ensure_seed_data() -> None:
    s = _store()
    if s["doctors"]:
        return

    doctors = [
        Doctor(
            doctor_id=new_id("DOC"),
            full_name="Dr. Asha Iyer",
            department="Cardiology",
            specialization="Interventional Cardiology",
            phone="+91 98765 43210",
            email="asha.iyer@demo-hospital.local",
            consulting_fee=800,
        ),
        Doctor(
            doctor_id=new_id("DOC"),
            full_name="Dr. Rohit Menon",
            department="Orthopedics",
            specialization="Sports Medicine",
            phone="+91 98765 00001",
            email="rohit.menon@demo-hospital.local",
            consulting_fee=700,
        ),
        Doctor(
            doctor_id=new_id("DOC"),
            full_name="Dr. Nandini Rao",
            department="Dermatology",
            specialization="Clinical Dermatology",
            phone="+91 98765 00002",
            email="nandini.rao@demo-hospital.local",
            consulting_fee=600,
        ),
        Doctor(
            doctor_id=new_id("DOC"),
            full_name="Dr. Vikram Shah",
            department="General Medicine",
            specialization="Internal Medicine",
            phone="+91 98765 00003",
            email="vikram.shah@demo-hospital.local",
            consulting_fee=500,
        ),
    ]
    for d in doctors:
        s["doctors"][d.doctor_id] = asdict(d)


def list_doctors(department: Optional[str] = None) -> List[Doctor]:
    s = _store()
    docs = [Doctor(**d) for d in s["doctors"].values()]
    docs.sort(key=lambda x: (x.department.lower(), x.full_name.lower()))
    if department and department != "All":
        docs = [d for d in docs if d.department == department]
    return docs


def doctor_departments() -> List[str]:
    docs = list_doctors()
    depts = sorted({d.department for d in docs})
    return ["All", *depts]


def create_patient(
    full_name: str,
    gender: str,
    dob: date,
    phone: str,
    email: Optional[str],
    blood_group: Optional[str],
    address: Optional[str],
) -> Patient:
    s = _store()
    p = Patient(
        patient_id=new_id("PAT"),
        full_name=normalize_spaces(full_name),
        gender=gender,  # type: ignore[assignment]
        dob=dob,
        phone=normalize_spaces(phone),
        email=normalize_spaces(email) if email else None,
        blood_group=normalize_spaces(blood_group) if blood_group else None,
        address=normalize_spaces(address) if address else None,
        created_at=now(),
    )
    s["patients"][p.patient_id] = asdict(p)
    return p


def list_patients() -> List[Patient]:
    s = _store()
    pts = [Patient(**p) for p in s["patients"].values()]
    pts.sort(key=lambda x: x.created_at, reverse=True)
    return pts


def get_patient(patient_id: str) -> Optional[Patient]:
    s = _store()
    p = s["patients"].get(patient_id)
    return Patient(**p) if p else None


def create_appointment(
    patient_id: str,
    doctor_id: str,
    scheduled_for: datetime,
    reason: str,
) -> Appointment:
    s = _store()
    appt = Appointment(
        appointment_id=new_id("APT"),
        patient_id=patient_id,
        doctor_id=doctor_id,
        scheduled_for=scheduled_for,
        reason=normalize_spaces(reason),
        status="Booked",
        created_at=now(),
    )
    s["appointments"][appt.appointment_id] = asdict(appt)
    return appt


def list_appointments(
    *,
    start: Optional[datetime] = None,
    end: Optional[datetime] = None,
    status: Optional[str] = None,
) -> List[Appointment]:
    s = _store()
    appts = [Appointment(**a) for a in s["appointments"].values()]
    if start:
        appts = [a for a in appts if a.scheduled_for >= start]
    if end:
        appts = [a for a in appts if a.scheduled_for <= end]
    if status and status != "All":
        appts = [a for a in appts if a.status == status]
    appts.sort(key=lambda x: x.scheduled_for)
    return appts


def set_appointment_status(appointment_id: str, status: str) -> None:
    s = _store()
    a = s["appointments"].get(appointment_id)
    if not a:
        return
    a["status"] = status
    s["appointments"][appointment_id] = a


def doctors_by_id() -> Dict[str, Doctor]:
    s = _store()
    return {k: Doctor(**v) for k, v in s["doctors"].items()}


def patients_df() -> pd.DataFrame:
    pts = list_patients()
    if not pts:
        return pd.DataFrame(columns=["patient_id", "full_name", "gender", "dob", "phone", "email", "created_at"])
    df = pd.DataFrame([asdict(p) for p in pts])
    return df


def appointments_df() -> pd.DataFrame:
    appts = list_appointments()
    if not appts:
        return pd.DataFrame(
            columns=[
                "appointment_id",
                "patient_id",
                "doctor_id",
                "scheduled_for",
                "reason",
                "status",
                "created_at",
            ]
        )
    df = pd.DataFrame([asdict(a) for a in appts])
    return df


def default_schedule_window() -> Tuple[datetime, datetime]:
    today = date.today()
    start = datetime.combine(today, time(0, 0))
    end = start + timedelta(days=7)
    return start, end

