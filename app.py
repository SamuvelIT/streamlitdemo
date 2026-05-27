import streamlit as st

from hospital.state import ensure_seed_data
from hospital.nav import render_nav
from hospital.ui import load_css


st.set_page_config(
    page_title="Hospital Demo",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def main() -> None:
    load_css()
    ensure_seed_data()
    render_nav("home")

    st.title("Hospital Demo")
    st.caption("Use the top navigation bar to switch pages.")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader("Front desk")
        st.write("- Register patients\n- Book appointments\n- View schedules")
    with col2:
        st.subheader("Clinical")
        st.write("- Browse doctor directory\n- Filter by department")
    with col3:
        st.subheader("Management")
        st.write("- View dashboard KPIs\n- Export basic data")

    st.info(
        "This is a demo app using in-memory session state. "
        "Data resets when the Streamlit session restarts."
    )


if __name__ == "__main__":
    main()

