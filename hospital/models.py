from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from typing import Literal, Optional


Gender = Literal["Male", "Female", "Other"]


@dataclass(frozen=True)
class Patient:
    patient_id: str
    full_name: str
    gender: Gender
    dob: date
    phone: str
    email: Optional[str]
    blood_group: Optional[str]
    address: Optional[str]
    created_at: datetime


@dataclass(frozen=True)
class Doctor:
    doctor_id: str
    full_name: str
    department: str
    specialization: str
    phone: str
    email: str
    consulting_fee: int


@dataclass(frozen=True)
class Appointment:
    appointment_id: str
    patient_id: str
    doctor_id: str
    scheduled_for: datetime
    reason: str
    status: Literal["Booked", "Completed", "Cancelled"]
    created_at: datetime

