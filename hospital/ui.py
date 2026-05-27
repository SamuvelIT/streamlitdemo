from __future__ import annotations

from pathlib import Path

import streamlit as st


def load_css() -> None:
    """
    Apply global CSS from assets/style.css.

    Streamlit multi-page apps don't automatically share runtime state between
    files, so each page should call this once near the top.
    """

    css_path = Path(__file__).resolve().parents[1] / "assets" / "style.css"
    if not css_path.exists():
        return

    st.markdown(f"<style>\n{css_path.read_text(encoding='utf-8')}\n</style>", unsafe_allow_html=True)

