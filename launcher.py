"""Network launcher for the dashboards hosted on testingdashboard."""

import streamlit as st

from shared.theme import SHARED_CSS


DASHBOARDS = (
    ("Operations", "http://testingdashboard:8502"),
    ("Analysis", "http://testingdashboard:8501"),
    ("Metrology (WIP)", "http://testingdashboard:8504"),
    ("Grafana West", "http://testingdashboard:3000"),
    ("Grafana East", "http://evoloh-east-fat1:3000/"),
)


st.set_page_config(
    page_title="Dashboard²",
    layout="centered",
    initial_sidebar_state="collapsed",
)
st.markdown(SHARED_CSS, unsafe_allow_html=True)
st.markdown(
    """
    <style>
    .block-container, [data-testid="stMainBlockContainer"] {
        max-width: 1000px !important;
        margin-left: auto;
        margin-right: auto;
    }
    </style>
    """,
    unsafe_allow_html=True,
)
st.logo("misc/evologo_white.png", size="large")

st.title("Dashboard²")

for start in range(0, len(DASHBOARDS), 3):
    dashboards = DASHBOARDS[start : start + 3]
    columns = st.columns(3)
    for column, (name, url) in zip(columns, dashboards):
        with column:
            with st.container(border=True):
                st.subheader(name)
                st.link_button(
                    f"Open {name}",
                    url,
                    type="primary",
                    use_container_width=True,
                )
