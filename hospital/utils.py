from __future__ import annotations

import re
import secrets
from datetime import datetime


_PHONE_RE = re.compile(r"^[0-9+()\\-\\s]{7,20}$")


def new_id(prefix: str) -> str:
    # Human-friendly unique ID for demo use.
    return f"{prefix}-{secrets.token_hex(4)}"


def now() -> datetime:
    return datetime.now()


def is_valid_phone(phone: str) -> bool:
    return bool(_PHONE_RE.match(phone.strip()))


def normalize_spaces(s: str) -> str:
    return " ".join((s or "").split())

