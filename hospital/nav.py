from __future__ import annotations

from dataclasses import dataclass
from typing import List

import streamlit as st


@dataclass(frozen=True)
class NavItem:
    key: str
    label: str
    target: str


def nav_items() -> List[NavItem]:
    return [
        NavItem("home", "🏥 Home", "app.py"),
        NavItem("patients", "🧾 Patients", "pages/1_🧾_Patient_Registration.py"),
        NavItem("appointments", "📅 Appointments", "pages/2_📅_Appointments.py"),
        NavItem("doctors", "🩺 Doctors", "pages/3_🩺_Doctors_Directory.py"),
        NavItem("dashboard", "📊 Dashboard", "pages/4_📊_Dashboard.py"),
    ]


def render_nav(active_key: str) -> None:
    """
    Simple top navbar for Streamlit multi-page apps.

    - Hides the sidebar via CSS (see assets/style.css)
    - Uses buttons + st.switch_page for navigation
    """
    items = nav_items()

    with st.container():
        st.markdown('<div class="topnav-wrap">', unsafe_allow_html=True)
        cols = st.columns([1.6, *([1] * (len(items) - 1))])

        for idx, item in enumerate(items):
            with cols[idx]:
                is_active = item.key == active_key
                if st.button(
                    item.label,
                    key=f"nav_{item.key}",
                    disabled=is_active,
                    use_container_width=True,
                ):
                    st.switch_page(item.target)

        st.markdown("</div>", unsafe_allow_html=True)

