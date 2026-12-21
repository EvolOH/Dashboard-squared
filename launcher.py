"""Network launcher for the dashboards hosted on testingdashboard."""

import sqlite3
from contextlib import closing
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from shared.theme import SHARED_CSS


DASHBOARDS = (
    ("Operations", "http://testingdashboard:8502"),
    ("Analysis", "http://testingdashboard:8501"),
    ("Metrology (WIP)", "http://testingdashboard:8504"),
    ("Grafana", "http://testingdashboard:3000"),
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

if st.query_params.get("game") == "lab-run":
    game = components.declare_component("lab_run", path=str(Path(__file__).with_name("lab_run")))
    inserted = False
    with closing(sqlite3.connect(Path(__file__).with_name("lab_run_scores.sqlite3"))) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS runs (id TEXT PRIMARY KEY, name TEXT, score INTEGER)")
        rows = db.execute("SELECT name, score FROM runs ORDER BY score, rowid").fetchall()
        run = game(rows=[{"name": name, "score": score} for name, score in rows], key="lab_run")
        if isinstance(run, dict):
            name, score, run_id = run.get("name"), run.get("score"), run.get("id")
            if (isinstance(name, str) and 0 < len(name.strip()) <= 24
                    and type(score) is int and 0 <= score <= 2**31 - 1
                    and isinstance(run_id, str) and 0 < len(run_id) <= 64):
                inserted = db.execute("INSERT OR IGNORE INTO runs VALUES (?, ?, ?)",
                                      (run_id, name.strip(), score)).rowcount == 1
    if inserted:
        st.rerun()
    st.stop()

st.markdown('<h1>Dashboard<a href="?game=lab-run" target="_blank" rel="noopener" '
            'aria-label="Play EVOLOH Lab Run" style="color:inherit;text-decoration:none">²</a></h1>',
            unsafe_allow_html=True)

for start in range(0, len(DASHBOARDS), 2):
    dashboards = DASHBOARDS[start : start + 2]
    columns = st.columns(2)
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
