"""Shared visual theme for both Streamlit dashboards.

Inject SHARED_CSS once per app after st.set_page_config():
    st.markdown(SHARED_CSS, unsafe_allow_html=True)
"""

BRAND_TEAL = "#23b4c7"
BRAND_NAVY = "#04082c"

# Plotly figure defaults — use in update_layout() calls
PLOTLY_FONT = dict(family="Arial", size=14, color="#1f2937")
PLOT_BGCOLOR = "white"

SHARED_CSS = """<style>
[data-testid="baseButton-primary"] {
    background-color: #23b4c7 !important;
    border-color: #23b4c7 !important;
    color: #04082c !important;
}
[data-testid="baseButton-primary"]:hover {
    background-color: #1fa3b4 !important;
    border-color: #1fa3b4 !important;
}
[data-testid="stSidebar"], [data-testid="stSidebarContent"] {
    background-color: #d3e6ed;
}
[data-testid="stSidebar"] [data-testid="baseButton-secondary"] {
    background: transparent !important;
    border: none !important;
    color: #04082c !important;
    text-align: left !important;
    font-size: 0.88em !important;
    padding: 6px 12px !important;
    border-radius: 6px !important;
}
[data-testid="stSidebar"] [data-testid="baseButton-secondary"]:hover {
    background: rgba(35, 180, 199, 0.2) !important;
    color: #04082c !important;
}
[data-testid="stSidebar"] [data-testid="baseButton-primary"] {
    background: rgba(35, 180, 199, 0.2) !important;
    border: none !important;
    border-left: 3px solid #23b4c7 !important;
    color: #04082c !important;
    text-align: left !important;
    font-size: 0.88em !important;
    padding: 6px 12px !important;
    border-radius: 0 6px 6px 0 !important;
    font-weight: 600 !important;
}
[data-testid="stSidebar"] [data-testid="baseButton-primary"]:hover {
    background: rgba(35, 180, 199, 0.3) !important;
}
[data-testid="stSidebar"] hr {
    border-color: rgba(4, 8, 44, 0.15) !important;
    margin: 6px 0 !important;
}
[data-testid="stSidebar"] [data-testid="stRadio"] > div > label {
    margin: 2px 0 !important;
}
[data-testid="stModal"] [data-testid="baseButton-primary"] {
    font-size: 1.05rem !important;
    padding: 0.5rem 2rem !important;
    white-space: nowrap !important;
}
/* app.py sets layout="wide", but Streamlit's per-browser "Wide mode" setting can
   override it and cap the content column. Pin the container to the full window so the
   layout does not depend on a client-side preference. */
.block-container, [data-testid="stMainBlockContainer"] {
    padding-top: 2rem;
    max-width: 100% !important;
    padding-left: 3rem;
    padding-right: 3rem;
}
.stTabs [data-baseweb="tab-list"] { gap: 0.5rem; }
footer { visibility: hidden; }

/* Horizontal radios in main content → tab bar appearance */
:not([data-testid="stSidebar"]) [data-testid="stRadio"] > div[role="radiogroup"],
:not([data-testid="stSidebar"]) [data-testid="stRadio"] > div > div[role="radiogroup"] {
    gap: 0 !important;
    border-bottom: 2px solid #e5e7eb;
}
:not([data-testid="stSidebar"]) [data-testid="stRadio"] [role="radiogroup"] > label {
    padding: 0.5rem 1.25rem !important;
    border-bottom: 3px solid transparent !important;
    margin-bottom: -2px !important;
    border-radius: 0 !important;
    background: none !important;
    color: #6b7280 !important;
    font-weight: 500 !important;
    cursor: pointer !important;
}
:not([data-testid="stSidebar"]) [data-testid="stRadio"] [role="radiogroup"] > label:has(input:checked) {
    border-bottom: 3px solid #23b4c7 !important;
    color: #04082c !important;
    font-weight: 600 !important;
}
:not([data-testid="stSidebar"]) [data-testid="stRadio"] [role="radiogroup"] > label:hover {
    color: #04082c !important;
    background: rgba(35, 180, 199, 0.06) !important;
}
:not([data-testid="stSidebar"]) [data-testid="stRadio"] input[type="radio"] {
    display: none !important;
}
</style>"""
