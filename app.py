"""
app.py – Employment & Skill-Gap Visualization (2023–2025)
BMSCE · CSE · Data Exploration & Visualization (DEV – 23CS5PCDEV)
Team: Shirisha B R · Akshatha H R · Shravan Shekhar Siddappagol · Shivkumar
"""

import os
import re
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st

st.set_page_config(
    page_title="SkillMap Studio · Employment & Skill-Gap Intelligence",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Unified Design System Tokens (Plotly + CSS) ──────────────────────────────
PALETTE = ["#E11D48", "#4F46E5", "#D97706", "#059669", "#7C3AED", "#0284C7", "#F97316"]

pio.templates["editorial_light"] = go.layout.Template(
    layout=go.Layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(family="Plus Jakarta Sans, Inter, sans-serif", color="#1E293B", size=12),
        colorway=PALETTE,
        xaxis=dict(
            gridcolor="#F1F5F9",
            linecolor="#CBD5E1",
            zerolinecolor="#E2E8F0",
            tickfont=dict(color="#475569", size=11),
            title_font=dict(color="#334155", size=12),
        ),
        yaxis=dict(
            gridcolor="#F1F5F9",
            linecolor="#CBD5E1",
            zerolinecolor="#E2E8F0",
            tickfont=dict(color="#475569", size=11),
            title_font=dict(color="#334155", size=12),
        ),
        title=dict(font=dict(size=14, color="#0F172A", family="Plus Jakarta Sans, Inter, sans-serif")),
        legend=dict(
            bgcolor="rgba(255,255,255,0.95)",
            bordercolor="#E2E8F0",
            borderwidth=1,
            font=dict(color="#334155", size=11),
        ),
    )
)
pio.templates.default = "editorial_light"

# ═════════════════════════════════════════════════════════════════════════════
#  CLEAN LIGHT MODE · WARM EDITORIAL SUNSET DESIGN SYSTEM
# ═════════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --bg-canvas: #F8FAFC;
    --bg-surface: #FFFFFF;
    --bg-elevated: #F8FAFC;
    --bg-sidebar: #FFFFFF;
    --border-subtle: #E2E8F0;
    --border-accent: #C7D2FE;
    --text-primary: #0F172A;
    --text-secondary: #334155;
    --text-muted: #64748B;
    --accent-primary: #4F46E5;
    --accent-coral: #E11D48;
    --accent-amber: #D97706;
    --accent-emerald: #059669;
    --radius-sm: 8px;
    --radius-md: 12px;
    --radius-lg: 16px;
}

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* Canvas & Container */
[data-testid="stAppViewContainer"] {
    background-color: var(--bg-canvas);
}
[data-testid="block-container"] {
    padding-top: 1.1rem;
    padding-bottom: 2.5rem;
    max-width: 1440px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: var(--bg-sidebar);
    border-right: 1px solid var(--border-subtle);
}
section[data-testid="stSidebar"] [data-baseweb="tag"] {
    background-color: #EEF2FF !important;
    color: #4338CA !important;
    border: 1px solid #C7D2FE !important;
    border-radius: 6px !important;
    font-size: 0.75rem !important;
}
section[data-testid="stSidebar"] .stButton > button {
    background: #F1F5F9;
    color: var(--text-primary);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    font-weight: 600;
    width: 100%;
    padding: 0.48rem 1rem;
    transition: background 0.15s ease, border-color 0.15s ease;
}
section[data-testid="stSidebar"] .stButton > button:hover {
    background: #EEF2FF;
    border-color: var(--accent-primary);
    color: var(--accent-primary);
}

/* Sidebar Brand */
.brand-box {
    display: flex;
    align-items: center;
    gap: 11px;
    padding: 0.2rem 0 0.85rem 0;
    border-bottom: 1px solid var(--border-subtle);
    margin-bottom: 0.9rem;
}
.brand-mark {
    width: 34px;
    height: 34px;
    border-radius: 9px;
    background: linear-gradient(135deg, var(--accent-coral), var(--accent-primary));
    display: flex;
    align-items: center;
    justify-content: center;
    color: #FFFFFF;
    font-weight: 800;
    font-size: 0.85rem;
    letter-spacing: -0.04em;
    flex-shrink: 0;
}
.brand-name {
    font-size: 0.98rem;
    font-weight: 800;
    color: var(--text-primary);
    line-height: 1.15;
}
.brand-sub {
    font-size: 0.65rem;
    font-weight: 700;
    color: var(--accent-coral);
    letter-spacing: 0.9px;
    text-transform: uppercase;
}
.filter-summary {
    background: #F8FAFC;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    padding: 0.65rem 0.75rem;
    font-size: 0.76rem;
    color: var(--text-secondary);
    line-height: 1.55;
    margin-bottom: 0.75rem;
}
.filter-summary span { color: var(--accent-primary); font-weight: 700; }

/* Clean Editorial Header */
.studio-header {
    padding: 0.25rem 0 1rem 0;
    margin-bottom: 1rem;
    border-bottom: 1px solid var(--border-subtle);
}
.hero-kicker {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
    color: var(--accent-coral);
    margin-bottom: 0.4rem;
}
.hero-title {
    font-size: 1.9rem;
    font-weight: 800;
    letter-spacing: -0.03em;
    color: var(--text-primary);
    margin: 0 0 0.3rem 0;
    line-height: 1.15;
}
.hero-desc {
    font-size: 0.9rem;
    color: var(--text-muted);
    line-height: 1.55;
    margin: 0 0 0.85rem 0;
    max-width: 820px;
}
.brief-strip {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 10px;
}
.brief-cell {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    padding: 0.6rem 0.8rem;
    font-size: 0.76rem;
    color: var(--text-secondary);
    line-height: 1.4;
    box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
}
.brief-cell strong {
    display: block;
    font-size: 0.65rem;
    text-transform: uppercase;
    letter-spacing: 0.75px;
    color: var(--accent-primary);
    margin-bottom: 2px;
}

/* KPI Strip — Unified Light Cards, Same Baseline */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 12px;
    margin-bottom: 1.15rem;
}
.kpi-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 0.95rem 1.05rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
    transition: transform 0.15s ease, border-color 0.15s ease, box-shadow 0.15s ease;
}
.kpi-card:hover {
    transform: translateY(-2px);
    border-color: var(--border-accent);
    box-shadow: 0 6px 16px rgba(15, 23, 42, 0.06);
}
.kpi-label {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.75px;
    color: var(--text-muted);
    margin-bottom: 0.45rem;
}
.kpi-dot {
    width: 7px;
    height: 7px;
    border-radius: 999px;
    display: inline-block;
}
.kpi-value {
    font-family: 'JetBrains Mono', monospace;
    font-variant-numeric: tabular-nums;
    font-size: 1.45rem;
    font-weight: 800;
    color: var(--text-primary);
    line-height: 1.15;
    letter-spacing: -0.02em;
}
.kpi-delta {
    font-size: 0.74rem;
    font-weight: 500;
    color: var(--text-muted);
    margin-top: 0.3rem;
}

/* Clean Segmented Pill Navigation Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: #EEF2F6;
    border: 1px solid var(--border-subtle);
    border-radius: 12px;
    padding: 5px;
    gap: 4px;
    flex-wrap: wrap;
}
.stTabs [data-baseweb="tab-highlight"],
.stTabs [data-baseweb="tab-border"] {
    display: none !important;
}
.stTabs [data-baseweb="tab"] {
    height: 36px;
    border-radius: 8px !important;
    padding: 0 14px !important;
    font-size: 0.81rem;
    font-weight: 600;
    color: var(--text-muted);
    background: transparent !important;
    border: none !important;
    outline: none !important;
    box-shadow: none !important;
    transition: background 0.15s ease, color 0.15s ease;
}
.stTabs [data-baseweb="tab"]:hover {
    color: var(--text-primary);
    background: rgba(255, 255, 255, 0.55) !important;
}
.stTabs [data-baseweb="tab"]:focus,
.stTabs [data-baseweb="tab"]:focus-visible {
    outline: none !important;
    box-shadow: none !important;
}
.stTabs [aria-selected="true"] {
    background: #FFFFFF !important;
    color: var(--accent-primary) !important;
    box-shadow: 0 1px 4px rgba(15, 23, 42, 0.08), 0 0 0 1px rgba(15, 23, 42, 0.04) !important;
}

/* Unified White Cards */
[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: var(--bg-surface);
    border: 1px solid var(--border-subtle) !important;
    border-radius: var(--radius-md) !important;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03);
}

/* Section Headers */
.sec-head {
    margin: 0.4rem 0 1rem 0;
    padding-bottom: 0.7rem;
    border-bottom: 1px solid var(--border-subtle);
}
.sec-title {
    font-size: 1.12rem;
    font-weight: 800;
    color: var(--text-primary);
    margin: 0;
    letter-spacing: -0.015em;
}
.sec-sub {
    font-size: 0.8rem;
    color: var(--text-muted);
    margin: 2px 0 0 0;
}

/* Graph Explanation Block */
.graph-note {
    background: #F8FAFC;
    border: 1px solid var(--border-subtle);
    border-left: 3px solid var(--accent-coral);
    border-radius: var(--radius-sm);
    padding: 0.7rem 0.9rem;
    margin-top: 0.45rem;
    font-size: 0.8rem;
    color: var(--text-secondary);
    line-height: 1.55;
}
.graph-note b { color: var(--text-primary); }

/* Callout Tiles */
.box-row {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 12px;
    margin-top: 0.85rem;
}
.info-tile {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 0.85rem 1rem;
    font-size: 0.82rem;
    color: var(--text-secondary);
    line-height: 1.5;
    box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
}
.info-tile strong {
    display: block;
    margin-bottom: 4px;
    font-size: 0.85rem;
    color: var(--text-primary);
}
.tile-indigo { border-left: 3px solid var(--accent-primary); }
.tile-mint   { border-left: 3px solid var(--accent-emerald); }
.tile-amber  { border-left: 3px solid var(--accent-amber); }

/* Native Metrics & Buttons */
[data-testid="stMetric"] {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 0.85rem 1rem;
    box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
}
[data-testid="stMetricDelta"],
[data-testid="stMetricDelta"] > div {
    background: transparent !important;
}
[data-testid="stMain"] .stDownloadButton > button,
[data-testid="stMain"] .stButton > button {
    background: var(--accent-primary);
    color: #FFFFFF;
    border: none;
    border-radius: var(--radius-sm);
    font-weight: 600;
    transition: background 0.15s ease, transform 0.15s ease;
}
[data-testid="stMain"] .stDownloadButton > button:hover,
[data-testid="stMain"] .stButton > button:hover {
    background: #4338CA;
    transform: translateY(-1px);
    color: #FFFFFF;
}

/* Footer */
.footer-bar {
    text-align: center;
    color: var(--text-muted);
    font-size: 0.78rem;
    padding: 1.25rem 0 0.25rem 0;
    border-top: 1px solid var(--border-subtle);
    margin-top: 1.75rem;
}
.footer-bar strong { color: var(--text-primary); }

/* Responsive Breakpoints */
@media (max-width: 1100px) {
    .brief-strip { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .kpi-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); }
}
@media (max-width: 768px) {
    .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .box-row { grid-template-columns: 1fr; }
    .brief-strip { grid-template-columns: 1fr; }
    .hero-title { font-size: 1.45rem; }
}
@media (max-width: 480px) {
    .kpi-grid { grid-template-columns: 1fr; }
}
</style>
""", unsafe_allow_html=True)

# ── Data Loading ─────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    csv_path = "cleaned_employment_data.csv"
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"{csv_path} not found. Run clean_data.py first.")
    return pd.read_csv(csv_path)

df_full = load_data()

if "entered_dashboard" not in st.session_state:
    st.session_state["entered_dashboard"] = False

# ═════════════════════════════════════════════════════════════════════════════
#  PAGE 1: PROJECT DETAILS LANDING VIEW
# ═════════════════════════════════════════════════════════════════════════════
if not st.session_state["entered_dashboard"]:
    st.markdown("""
    <div class="studio-header">
      <div class="hero-kicker">BMSCE · Dept. of CSE · Data Exploration &amp; Visualization (23CS5PCDEV)</div>
      <div class="hero-title">Employment &amp; Skill-Gap Visualization (2023–2025)</div>
      <p class="hero-desc">
        An end-to-end data analytics, statistical testing, and machine learning platform examining
        <strong>23,200 Indian tech job postings</strong> across 6 core roles and 15 tech hubs to uncover
        skill shifts, compensation benchmarks, and graduate readiness gaps.
      </p>
    </div>
    """, unsafe_allow_html=True)

    cta_l, cta_r = st.columns([1.4, 3.6])
    with cta_l:
        if st.button("Enter Main Dashboard  →", type="primary", use_container_width=True, key="enter_top"):
            st.session_state["entered_dashboard"] = True
            st.rerun()

    st.markdown("""
    <div class="brief-strip" style="margin-top:0.9rem;margin-bottom:1.1rem;">
      <div class="brief-cell">
        <strong>Problem &amp; Goal</strong>
        Bridge the gap between evolving industry skill demands (GenAI, Cloud, DevOps) and fresh engineering graduate readiness.
      </div>
      <div class="brief-cell">
        <strong>Dataset &amp; Pipeline</strong>
        23,200 standardized rows × 12 columns (2023–2025), 0 missing values, skill normalization, and IQR outlier auditing.
      </div>
      <div class="brief-cell">
        <strong>Analytics &amp; AI</strong>
        9 interactive visualizations, Kruskal-Wallis H-Test, HistGradientBoosting salary predictor, and K-Means 4-cluster market tiers.
      </div>
      <div class="brief-cell">
        <strong>Tech Stack</strong>
        Python · Streamlit · Pandas · NumPy · Plotly · scikit-learn · SciPy
      </div>
    </div>
    """, unsafe_allow_html=True)

    d_col1, d_col2 = st.columns([1.25, 1], gap="medium")
    with d_col1:
        with st.container(border=True):
            st.markdown("#### 10 Analytical Objectives Covered")
            obj_overview = pd.DataFrame([
                ("1. Core Skill Demand", "Rank top technical skills across India's 2023–2025 tech postings."),
                ("2. 3-Year Skill Evolution", "Track multi-year adoption shifts (GenAI, LLMs, Docker, Cloud)."),
                ("3. Salary Distribution", "Measure overall LPA spread, median, mean, and IQR."),
                ("4. Role Compensation", "Compare pay bands across 6 core tech job roles."),
                ("5. Regional Hubs", "Benchmark median salaries across top Indian tech cities."),
                ("6. Career Multipliers", "Quantify salary growth from Fresher to Senior (6+ Yrs)."),
                ("7. Seniority Composition", "Examine Fresher vs. Junior, Mid-Level, and Senior demand."),
                ("8. Workplace Flexibility", "Compare On-Site, Hybrid, and Remote availability by role."),
                ("9. Skill × Role Clusters", "Map exact technology stacks required by each job role."),
                ("10. Fresher Skill-Gap", "Identify high-barrier deficits between industry and fresher hiring."),
            ], columns=["Objective", "Focus"])
            st.dataframe(obj_overview, use_container_width=True, hide_index=True)

    with d_col2:
        with st.container(border=True):
            st.markdown("#### Inside the Main Dashboard")
            st.markdown(
                "- **Tabs 1–5:** Interactive EDA charts with **Graph Details**, **What it shows**, and **Key insight**.\n"
                "- **Tab 6–7:** Live **Data Explorer** (CSV export) & **10 Objectives** resolution table.\n"
                "- **Tab 8–9:** **ML Salary Predictor**, **Kruskal-Wallis H-Test**, **Resume AI** & **K-Means Clusters**."
            )

        with st.container(border=True):
            st.markdown("#### Key Dataset & Model Highlights")
            st.markdown(
                "- **23,200** cleaned job postings (2023–2025) across **6** core roles & **15** Indian cities.\n"
                "- **Zero missing values** with IQR salary outlier auditing & canonical skill normalization.\n"
                "- **ML Predictor:** `HistGradientBoostingRegressor` (`R² = 0.607`, `MAE = ±₹4.55 LPA`)."
            )

    cta_b1, cta_b2 = st.columns([1.4, 3.6])
    with cta_b1:
        if st.button("Launch Main Dashboard  →", type="primary", use_container_width=True, key="enter_bottom"):
            st.session_state["entered_dashboard"] = True
            st.rerun()

    st.stop()

# ═════════════════════════════════════════════════════════════════════════════
#  PAGE 2: MAIN DASHBOARD
# ═════════════════════════════════════════════════════════════════════════════
# ── Sidebar Controls ─────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="brand-box">
      <div class="brand-mark">PP</div>
      <div>
        <div class="brand-name">SkillMap Studio</div>
        <div class="brand-sub">PixelPioneers Design</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("← Project Details", key="back_to_details"):
        st.session_state["entered_dashboard"] = False
        st.rerun()

    st.markdown("#### Dataset Filters")
    years_avail = sorted(df_full["Year"].unique().tolist())
    roles_avail = sorted(df_full["Job_Role"].unique().tolist())
    locs_avail = sorted(df_full["Location"].unique().tolist())
    top8_cities = df_full["Location"].value_counts().head(8).index.tolist()
    tier_opts = ["Fresher (0-1 Yrs)", "Junior (1-3 Yrs)", "Mid-Level (3-6 Yrs)", "Senior (6+ Yrs)"]
    mode_opts = ["On-Site", "Hybrid", "Remote"]

    with st.expander("Filter Controls (5 Dimensions)", expanded=False):
        sel_years = st.multiselect("Year", years_avail, default=years_avail)
        sel_roles = st.multiselect("Job Role", roles_avail, default=roles_avail)
        sel_locs = st.multiselect("Location", locs_avail, default=top8_cities)
        sel_tiers = st.multiselect("Experience Tier", tier_opts, default=tier_opts)
        sel_modes = st.multiselect("Work Mode", mode_opts, default=mode_opts)

    st.markdown(f"""
    <div class="filter-summary">
      <div>Years: <span>{len(sel_years)}/{len(years_avail)}</span> · Roles: <span>{len(sel_roles)}/{len(roles_avail)}</span></div>
      <div>Cities: <span>{len(sel_locs)}/{len(locs_avail)}</span> · Tiers: <span>{len(sel_tiers)}/4</span> · Modes: <span>{len(sel_modes)}/3</span></div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Reset All Filters"):
        st.rerun()

    st.markdown("---")
    st.markdown("""
    **Project Metadata**
    - **Institution:** BMSCE – CSE
    - **Course:** DEV (`23CS5PCDEV`)
    - **Dataset:** 23,200 Rows × 12 Cols
    - **Period:** 2023 – 2025
    """)

# Apply filters
fdf = df_full[
    df_full["Year"].isin(sel_years)
    & df_full["Job_Role"].isin(sel_roles)
    & df_full["Location"].isin(sel_locs)
    & df_full["Experience_Tier"].isin(sel_tiers)
    & df_full["Work_Mode"].isin(sel_modes)
]

# ── Clean Editorial Header + Project Brief ────────────────────────────────────
st.markdown("""
<div class="studio-header">
  <div class="hero-kicker">BMSCE · CSE · DEV AAT (23CS5PCDEV) · 2023–2025</div>
  <div class="hero-title">Employment &amp; Skill-Gap Intelligence</div>
  <p class="hero-desc">
    Market analytics across <strong>23,200</strong> Indian tech postings — tracking skill demand shifts,
    compensation benchmarks, fresher skill gaps, ML salary prediction, and career fit.
  </p>
  <div class="brief-strip">
    <div class="brief-cell">
      <strong>Goal</strong>
      Identify top skills, pay trends, and graduate readiness gaps across India.
    </div>
    <div class="brief-cell">
      <strong>Dataset</strong>
      23,200 clean records · 12 columns · 0 nulls · 6 roles &amp; 15 cities.
    </div>
    <div class="brief-cell">
      <strong>Scope</strong>
      9 charts · 10 objectives · ML predictor · H-Test &amp; Resume AI.
    </div>
    <div class="brief-cell">
      <strong>Team</strong>
      Shirisha B R · Akshatha H R · Shravan S · Shivkumar
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── KPI Strip ────────────────────────────────────────────────────────────────
N = len(fdf)
med_sal = fdf["Salary_Numeric"].median() if N > 0 else 0.0
avg_sal = fdf["Salary_Numeric"].mean() if N > 0 else 0.0

if N > 0:
    _ss = fdf["Skills_Clean"].dropna().apply(lambda x: [s.strip() for s in str(x).split(",") if s.strip()])
    _ex = _ss.explode()
    _ex = _ex[_ex.str.len() > 1]
    top_sk = _ex.value_counts().index[0].title() if len(_ex) > 0 else "N/A"
    top_sh = round(_ex.value_counts().iloc[0] / N * 100, 1) if len(_ex) > 0 else 0.0
else:
    top_sk, top_sh = "N/A", 0.0

fr_n = int((fdf["Experience_Tier"] == "Fresher (0-1 Yrs)").sum())
fr_p = round(fr_n / N * 100, 1) if N > 0 else 0.0
rm_n = int((fdf["Work_Mode"] == "Remote").sum())
rm_p = round(rm_n / N * 100, 1) if N > 0 else 0.0

st.markdown(f"""
<div class="kpi-grid">
  <div class="kpi-card">
    <div class="kpi-label"><span class="kpi-dot" style="background:#4F46E5"></span>Total Postings</div>
    <div class="kpi-value">{N:,}</div>
    <div class="kpi-delta">{N / len(df_full) * 100:.1f}% of master dataset</div>
  </div>
  <div class="kpi-card">
    <div class="kpi-label"><span class="kpi-dot" style="background:#E11D48"></span>Median Salary</div>
    <div class="kpi-value">₹{med_sal:.1f} LPA</div>
    <div class="kpi-delta">Mean: ₹{avg_sal:.1f} LPA</div>
  </div>
  <div class="kpi-card">
    <div class="kpi-label"><span class="kpi-dot" style="background:#059669"></span>#1 In-Demand Skill</div>
    <div class="kpi-value">{top_sk}</div>
    <div class="kpi-delta">{top_sh}% market penetration</div>
  </div>
  <div class="kpi-card">
    <div class="kpi-label"><span class="kpi-dot" style="background:#D97706"></span>Fresher Share</div>
    <div class="kpi-value">{fr_p}%</div>
    <div class="kpi-delta">{fr_n:,} entry-level roles</div>
  </div>
  <div class="kpi-card">
    <div class="kpi-label"><span class="kpi-dot" style="background:#7C3AED"></span>Fully Remote</div>
    <div class="kpi-value">{rm_p}%</div>
    <div class="kpi-delta">{rm_n:,} remote postings</div>
  </div>
</div>
""", unsafe_allow_html=True)

if N == 0:
    st.warning("No records match the current filters. Broaden your selection in the sidebar.")
    st.stop()

# ── Navigation Tabs ──────────────────────────────────────────────────────────
T = st.tabs([
    "Skill Demand",
    "Salary Landscape",
    "Roles & Modes",
    "Skill Heatmap",
    "Fresher Skill-Gap",
    "Data Explorer",
    "10 Objectives",
    "ML & Stats",
    "Resume AI",
])

def style_fig(fig, height=450, **kwargs):
    fig.update_layout(height=height, margin=dict(l=12, r=20, t=46, b=20), **kwargs)
    return fig

def explain_chart(shows: str, insight: str, details: str = ""):
    detail_line = f"<b>Graph Details:</b> {details}<br>" if details else ""
    st.markdown(
        f'<div class="graph-note">{detail_line}'
        f'<b>What it shows:</b> {shows}<br>'
        f'<b>Key insight:</b> {insight}</div>',
        unsafe_allow_html=True,
    )

# ═════════════════════════════════════════════════════════════════════════════
# TAB 1: Skill Demand & YoY Trends
# ═════════════════════════════════════════════════════════════════════════════
with T[0]:
    st.markdown("""
    <div class="sec-head">
      <div class="sec-title">In-Demand Technical Skills &amp; Multi-Year Evolution</div>
      <div class="sec-sub">Top 15 technical skills by posting frequency and 2023–2025 adoption trajectory</div>
    </div>""", unsafe_allow_html=True)

    c1, c2 = st.columns(2, gap="medium")

    ss = fdf["Skills_Clean"].dropna().apply(lambda x: [s.strip() for s in str(x).split(",") if s.strip()])
    ex = ss.explode()
    ex = ex[ex.str.len() > 1]
    t15 = ex.value_counts().head(15).reset_index()
    t15.columns = ["Skill", "Count"]
    t15["Pct"] = (t15["Count"] / N * 100).round(1)
    t15["Skill"] = t15["Skill"].str.title()

    with c1:
        with st.container(border=True):
            fig = px.bar(
                t15.sort_values("Count"),
                x="Count",
                y="Skill",
                orientation="h",
                text="Pct",
                color="Count",
                color_continuous_scale=["#FDE68A", "#F59E0B", "#E11D48"],
                title="<b>Top 15 Most Demanded Skills</b>",
            )
            fig.update_traces(
                texttemplate="%{x:,} (%{text}%)",
                textposition="outside",
                marker_line_width=0,
            )
            style_fig(fig, height=480, coloraxis_showscale=False, xaxis_title="Postings", yaxis_title="")
            fig.update_layout(margin=dict(l=10, r=70, t=46, b=20))
            st.plotly_chart(fig, use_container_width=True)
            explain_chart(
                "Ranks the top 15 technical skills by job posting count and percentage share in your filtered view.",
                f"<b>{top_sk}</b> leads at <b>{top_sh}%</b> market penetration, followed by SQL and Machine Learning as core foundations.",
                details=f"Horizontal Bar Chart | X: Posting Count &amp; % Share | Y: Skill Name | Sample: {N:,} filtered postings",
            )

    with c2:
        with st.container(border=True):
            tracked = ["python", "sql", "machine learning", "genai", "llms", "docker", "aws"]
            yr_tot = df_full["Year"].value_counts().sort_index()
            s2 = df_full[["Year", "Skills_Clean"]].copy()
            s2["sk"] = s2["Skills_Clean"].dropna().apply(lambda x: [t.strip() for t in str(x).split(",") if t.strip()])
            ex2 = s2.explode("sk")
            ex2 = ex2[ex2["sk"].str.len() > 1]

            rows = []
            for yr in [2023, 2024, 2025]:
                sub = ex2[ex2["Year"] == yr]
                for sk in tracked:
                    rows.append({
                        "Year": yr,
                        "Skill": sk.title(),
                        "Prevalence_%": round((sub["sk"] == sk).sum() / yr_tot[yr] * 100, 2),
                    })
            tdf = pd.DataFrame(rows)

            fig2 = px.line(
                tdf,
                x="Year",
                y="Prevalence_%",
                color="Skill",
                markers=True,
                title="<b>3-Year Skill Trajectory (2023–2025)</b>",
                color_discrete_sequence=PALETTE,
            )
            fig2.update_traces(line_width=2.6, marker_size=8)
            style_fig(
                fig2,
                height=480,
                xaxis=dict(tickmode="array", tickvals=[2023, 2024, 2025]),
                xaxis_title="Calendar Year",
                yaxis_title="Market Share (% of Postings)",
                legend_title="Technology",
            )
            st.plotly_chart(fig2, use_container_width=True)
            explain_chart(
                "Tracks year-over-year percentage adoption of 7 key technologies from 2023 to 2025 across all 23,200 jobs.",
                "<b>GenAI</b> and <b>LLMs</b> surged from under 3% in 2023 to over 35% in 2025 (+1,369%), while Python and SQL stayed steady above 30%.",
                details="Multi-Line Trend Chart | X: Year (2023–2025) | Y: Market Share (%) | Tracks 7 core skills",
            )

# ═════════════════════════════════════════════════════════════════════════════
# TAB 2: Salary Landscape
# ═════════════════════════════════════════════════════════════════════════════
with T[1]:
    st.markdown("""
    <div class="sec-head">
      <div class="sec-title">Compensation Distribution &amp; Geographic Variance</div>
      <div class="sec-sub">Overall LPA spread, role-wise salary quartiles, and top Indian tech hub benchmarks</div>
    </div>""", unsafe_allow_html=True)

    c1, c2 = st.columns(2, gap="medium")
    with c1:
        with st.container(border=True):
            fig = px.histogram(
                fdf,
                x="Salary_Numeric",
                nbins=35,
                marginal="box",
                color_discrete_sequence=["#4F46E5"],
                title="<b>Salary Distribution (LPA)</b>",
            )
            fig.add_vline(
                x=med_sal, line_dash="dash", line_color="#059669",
                annotation_text=f"Median ₹{med_sal:.1f}", annotation_font_color="#059669",
            )
            fig.add_vline(
                x=avg_sal, line_dash="dot", line_color="#E11D48",
                annotation_text=f"Mean ₹{avg_sal:.1f}", annotation_font_color="#E11D48",
            )
            style_fig(fig, height=430, xaxis_title="Salary (LPA)", yaxis_title="Job Count")
            st.plotly_chart(fig, use_container_width=True)
            explain_chart(
                "Shows the overall spread of annual salaries (LPA) with a marginal box plot and Median/Mean reference lines.",
                f"Median pay is <b>₹{med_sal:.1f} LPA</b> and Mean is <b>₹{avg_sal:.1f} LPA</b>; the right-skewed tail reflects high-paying senior AI/engineering packages.",
                details=f"Histogram + Marginal Box Plot (35 bins) | X: Salary (LPA) | Y: Job Count | N = {N:,}",
            )

    with c2:
        with st.container(border=True):
            order = fdf.groupby("Job_Role")["Salary_Numeric"].median().sort_values(ascending=False).index.tolist()
            fig2 = px.box(
                fdf,
                x="Salary_Numeric",
                y="Job_Role",
                color="Job_Role",
                category_orders={"Job_Role": order},
                title="<b>Salary Distribution by Job Role</b>",
                color_discrete_sequence=PALETTE,
            )
            style_fig(fig2, height=430, showlegend=False, xaxis_title="Salary (LPA)", yaxis_title="")
            st.plotly_chart(fig2, use_container_width=True)
            top_r_name = order[0] if order else "N/A"
            explain_chart(
                "Compares salary medians, interquartile ranges (IQR), and outliers across all 6 core tech job roles.",
                f"<b>{top_r_name}</b> leads compensation, while Data &amp; Business Analyst roles show tighter, entry-friendly salary bands.",
                details="Horizontal Box Plot (sorted by Median LPA) | X: Salary (LPA) | Y: Job Role | Box = Q1–Q3, Line = Median",
            )

    st.markdown("#### Geographic Salary Benchmark — Top Indian Tech Hubs")
    city_tbl = (
        fdf.groupby("Location")["Salary_Numeric"]
        .agg(Postings="count", Median_LPA="median", Mean_LPA="mean", Min_LPA="min", Max_LPA="max")
        .round(2)
        .sort_values("Median_LPA", ascending=False)
        .reset_index()
    )

    c3, c4 = st.columns([1.35, 0.65], gap="medium")
    with c3:
        with st.container(border=True):
            fig3 = px.bar(
                city_tbl.head(8),
                x="Location",
                y="Median_LPA",
                color="Median_LPA",
                color_continuous_scale=["#A7F3D0", "#10B981", "#047857"],
                text="Median_LPA",
                title="<b>Median Salary by Tech City (LPA)</b>",
            )
            fig3.update_traces(texttemplate="₹%{text:.1f}", textposition="outside", marker_line_width=0)
            style_fig(fig3, height=350, coloraxis_showscale=False, yaxis_title="Median LPA", xaxis_title="")
            st.plotly_chart(fig3, use_container_width=True)
            top_c_name = city_tbl.iloc[0]["Location"] if len(city_tbl) else "N/A"
            top_c_med = city_tbl.iloc[0]["Median_LPA"] if len(city_tbl) else 0.0
            explain_chart(
                "Compares median annual salary (LPA) across the top 8 Indian tech cities in the current filter.",
                f"<b>{top_c_name}</b> ranks #1 at <b>₹{top_c_med:.1f} LPA</b> median; Tier-1 hubs (Bangalore, Hyderabad, Pune, Gurgaon) consistently outpay smaller hubs.",
                details="Vertical Bar Chart | X: Top 8 Cities | Y: Median Salary (LPA) | Color intensity = Median pay",
            )
    with c4:
        with st.container(border=True):
            st.markdown("**City Compensation Summary**")
            st.dataframe(city_tbl.head(8), use_container_width=True, hide_index=True)

# ═════════════════════════════════════════════════════════════════════════════
# TAB 3: Roles & Work Modes
# ═════════════════════════════════════════════════════════════════════════════
with T[2]:
    st.markdown("""
    <div class="sec-head">
      <div class="sec-title">Job Role Structure: Seniority &amp; Work Mode Flexibility</div>
      <div class="sec-sub">Experience tier composition and remote/hybrid/on-site breakdown across roles</div>
    </div>""", unsafe_allow_html=True)

    c1, c2 = st.columns(2, gap="medium")
    exp_ord = ["Fresher (0-1 Yrs)", "Junior (1-3 Yrs)", "Mid-Level (3-6 Yrs)", "Senior (6+ Yrs)"]

    ec = pd.crosstab(fdf["Job_Role"], fdf["Experience_Tier"]).reindex(columns=exp_ord, fill_value=0)
    ep = ec.div(ec.sum(axis=1).replace(0, 1), axis=0) * 100
    ep_df = ep.reset_index().melt(id_vars="Job_Role", var_name="Experience_Tier", value_name="Pct")

    with c1:
        with st.container(border=True):
            fig = px.bar(
                ep_df,
                y="Job_Role",
                x="Pct",
                color="Experience_Tier",
                orientation="h",
                barmode="stack",
                title="<b>Experience Tier Composition (%)</b>",
                color_discrete_sequence=["#CBD5E1", "#818CF8", "#4F46E5", "#E11D48"],
            )
            style_fig(fig, height=440, xaxis_title="Percentage (%)", yaxis_title="",
                      legend=dict(orientation="h", y=-0.22))
            st.plotly_chart(fig, use_container_width=True)
            explain_chart(
                "Breaks down each job role into 100% stacked bars across Fresher, Junior, Mid-Level, and Senior tiers.",
                f"Senior (6+ Yrs) roles make up ~45% of demand, while Fresher entry share stands at <b>{fr_p}%</b>—highest in Analyst and Software Engineer tracks.",
                details="100% Horizontal Stacked Bar | X: Percentage (0–100%) | Y: Job Role | 4 Experience Tiers",
            )

    wm_ord = ["On-Site", "Hybrid", "Remote"]
    wc = pd.crosstab(fdf["Job_Role"], fdf["Work_Mode"]).reindex(columns=wm_ord, fill_value=0)
    wp = wc.div(wc.sum(axis=1).replace(0, 1), axis=0) * 100
    wp_df = wp.reset_index().melt(id_vars="Job_Role", var_name="Work_Mode", value_name="Pct")

    with c2:
        with st.container(border=True):
            fig2 = px.bar(
                wp_df,
                y="Job_Role",
                x="Pct",
                color="Work_Mode",
                orientation="h",
                barmode="stack",
                title="<b>Work Mode Flexibility (%)</b>",
                color_discrete_sequence=["#334155", "#F59E0B", "#059669"],
            )
            style_fig(fig2, height=440, xaxis_title="Percentage (%)", yaxis_title="",
                      legend=dict(orientation="h", y=-0.22))
            st.plotly_chart(fig2, use_container_width=True)
            explain_chart(
                "Shows the percentage split between On-Site, Hybrid, and Remote work modes for every job role.",
                "On-Site dominates overall, while <b>ML Engineers</b> and <b>Data Scientists</b> offer the greatest remote/hybrid flexibility (~26%).",
                details="100% Horizontal Stacked Bar | X: Percentage (0–100%) | Y: Job Role | 3 Work Modes",
            )

# ═════════════════════════════════════════════════════════════════════════════
# TAB 4: Skill × Role Heatmap
# ═════════════════════════════════════════════════════════════════════════════
with T[3]:
    st.markdown("""
    <div class="sec-head">
      <div class="sec-title">Technical Specialization: Skill × Job Role Heatmap</div>
      <div class="sec-sub">Percentage of job descriptions within each role explicitly requiring each skill</div>
    </div>""", unsafe_allow_html=True)

    top12 = ["python", "sql", "machine learning", "genai", "llms", "data analysis",
             "docker", "aws", "power bi", "tableau", "excel", "git"]
    top6r = ["Data Scientist", "ML Engineer", "Data Engineer",
             "Data Analyst", "Business Analyst", "Software Engineer"]

    sk2 = fdf[["Job_Role", "Skills_Clean"]].copy()
    sk2["sk"] = sk2["Skills_Clean"].dropna().apply(lambda x: [t.strip() for t in str(x).split(",") if t.strip()])
    ex_sub = sk2.explode("sk")

    mtx = []
    for sk in top12:
        row = []
        for rl in top6r:
            rt = (fdf["Job_Role"] == rl).sum()
            cnt = ((ex_sub["Job_Role"] == rl) & (ex_sub["sk"] == sk)).sum()
            row.append(round(cnt / rt * 100, 1) if rt > 0 else 0.0)
        mtx.append(row)

    with st.container(border=True):
        fig = go.Figure(go.Heatmap(
            z=mtx,
            x=top6r,
            y=[s.title() for s in top12],
            colorscale=[[0, "#FFFBEB"], [0.4, "#FDE68A"], [0.7, "#F97316"], [1, "#BE123C"]],
            text=[[f"{v:.1f}%" for v in r] for r in mtx],
            texttemplate="%{text}",
            textfont={"size": 12},
            colorbar=dict(title="Penetration (%)"),
        ))
        style_fig(fig, height=550, title="<b>Skill × Job Role Correlation Heatmap</b>",
                  xaxis_title="Job Role", yaxis_title="Technical Skill")
        st.plotly_chart(fig, use_container_width=True)
        explain_chart(
            "Displays a 12 × 6 matrix where each cell shows the % of postings for that role requiring that exact skill.",
            "Clear role specialization emerges: AI/ML roles cluster on Python, GenAI &amp; LLMs; Data Engineers on AWS/Docker; Analysts on SQL, Power BI &amp; Excel.",
            details="Annotated Correlation Heatmap | X: 6 Job Roles | Y: 12 Core Skills | Cell Value: Penetration %",
        )

    st.markdown("""
    <div class="box-row">
      <div class="info-tile tile-indigo">
        <strong>AI &amp; ML Cluster</strong>
        Python, Machine Learning, GenAI, and LLMs exceed 60% penetration across Data Scientist &amp; ML Engineer roles.
      </div>
      <div class="info-tile tile-mint">
        <strong>Data Engineering</strong>
        AWS, SQL, and Docker form the core infrastructure stack for Data Engineer postings (&gt;50%).
      </div>
      <div class="info-tile tile-amber">
        <strong>Analytics Stack</strong>
        SQL, Excel, Power BI, and Tableau define Data Analyst &amp; Business Analyst workflows.
      </div>
    </div>""", unsafe_allow_html=True)

# ═════════════════════════════════════════════════════════════════════════════
# TAB 5: Fresher Skill-Gap
# ═════════════════════════════════════════════════════════════════════════════
with T[4]:
    st.markdown("""
    <div class="sec-head">
      <div class="sec-title">Academic Skill-Gap: Industry Demands vs. Graduate Realities</div>
      <div class="sec-sub">Comparing overall enterprise demand against Fresher (0–1 Yrs) hiring requirements</div>
    </div>""", unsafe_allow_html=True)

    sg = df_full[["Experience_Tier", "Skills_Clean"]].copy()
    sg["sk"] = sg["Skills_Clean"].dropna().apply(lambda x: [t.strip() for t in str(x).split(",") if t.strip()])
    ex_sg = sg.explode("sk")
    ex_sg = ex_sg[ex_sg["sk"].str.len() > 1]

    tot_all = len(df_full)
    tot_fr = (df_full["Experience_Tier"] == "Fresher (0-1 Yrs)").sum()
    ind_c = ex_sg["sk"].value_counts()
    fr_c = ex_sg[ex_sg["Experience_Tier"] == "Fresher (0-1 Yrs)"]["sk"].value_counts()

    tech15 = ind_c.head(15).index.tolist()
    gap = pd.DataFrame(index=tech15)
    gap["Industry_%"] = (ind_c[tech15] / tot_all * 100).round(2)
    gap["Fresher_%"] = (fr_c.reindex(tech15).fillna(0) / tot_fr * 100).round(2)
    gap["Gap_%"] = (gap["Industry_%"] - gap["Fresher_%"]).round(2)
    gap["Demand_Ratio"] = (gap["Industry_%"] / gap["Fresher_%"].replace(0, 0.01)).round(2)
    gap["Category"] = gap["Gap_%"].apply(
        lambda v: "High Barrier" if v > 3 else ("Moderate Gap" if v > 0 else "Fresher Gateway")
    )
    gap.index = [s.title() for s in gap.index]
    gap = gap.reset_index().rename(columns={"index": "Skill"})

    with st.container(border=True):
        fig = go.Figure()
        fig.add_trace(go.Bar(
            y=gap["Skill"], x=gap["Industry_%"], name="Industry Overall Demand (%)",
            orientation="h", marker_color="#4F46E5", marker_line_width=0,
        ))
        fig.add_trace(go.Bar(
            y=gap["Skill"], x=gap["Fresher_%"], name="Fresher Entry Requirement (%)",
            orientation="h", marker_color="#F59E0B", marker_line_width=0,
        ))
        style_fig(
            fig,
            height=530,
            barmode="group",
            title="<b>Skill-Gap Comparison: Industry vs. Fresher Requirements</b>",
            xaxis_title="Frequency in Job Postings (%)",
            legend=dict(x=0.58, y=0.04),
        )
        st.plotly_chart(fig, use_container_width=True)
        explain_chart(
            "Compares overall industry skill demand (indigo) against Fresher 0–1 Yr entry requirements (amber) for the top 15 skills.",
            "Positive gaps (Python +4.9%, SQL +4.1%, AWS +3.6%, Docker +3.2%) highlight where fresh graduates face the steepest hiring barriers.",
            details="Grouped Horizontal Bar Chart | X: Posting Frequency (%) | Y: Top 15 Skills | Gap = Industry % − Fresher %",
        )

    with st.container(border=True):
        st.markdown("#### Detailed Skill-Gap Breakdown")
        st.dataframe(gap.sort_values("Gap_%", ascending=False), use_container_width=True, hide_index=True)

    st.markdown("""
    <div class="box-row">
      <div class="info-tile tile-amber">
        <strong>Cloud &amp; DevOps Deficit</strong>
        AWS (+3.6%) and Docker (+3.2%) represent key production-readiness gaps for engineering graduates.
      </div>
      <div class="info-tile tile-mint">
        <strong>Accessible Entry Gateways</strong>
        Data Analysis, Power BI, and Excel show near-zero gaps—portfolio projects strongly boost fresher hiring.
      </div>
      <div class="info-tile tile-indigo">
        <strong>Core Python &amp; SQL</strong>
        Over 27% of fresher roles require both; clean, modular Python and optimized SQL remain essential.
      </div>
    </div>""", unsafe_allow_html=True)

# ═════════════════════════════════════════════════════════════════════════════
# TAB 6: Interactive Data Explorer
# ═════════════════════════════════════════════════════════════════════════════
with T[5]:
    st.markdown("""
    <div class="sec-head">
      <div class="sec-title">Interactive Data Explorer &amp; Dataset Verification</div>
      <div class="sec-sub">Search, inspect, and export filtered employment records</div>
    </div>""", unsafe_allow_html=True)

    srch = st.text_input(
        "Search by Job Role, Location, Skill, or Industry",
        placeholder="e.g. Data Scientist, Bangalore, Python, FinTech...",
    )
    if srch:
        mask = (
            fdf["Job_Role"].str.contains(srch, case=False, na=False)
            | fdf["Location"].str.contains(srch, case=False, na=False)
            | fdf["Skills_Clean"].str.contains(srch, case=False, na=False)
            | fdf["Industry"].str.contains(srch, case=False, na=False)
        )
        disp = fdf[mask]
    else:
        disp = fdf

    with st.container(border=True):
        st.caption(f"Showing up to 200 of **{len(disp):,}** matching records.")
        st.dataframe(disp.head(200), use_container_width=True)

    st.download_button(
        "Download Filtered Dataset (CSV)",
        data=disp.to_csv(index=False).encode("utf-8"),
        file_name="filtered_employment_data.csv",
        mime="text/csv",
    )

# ═════════════════════════════════════════════════════════════════════════════
# TAB 7: 10 Objectives
# ═════════════════════════════════════════════════════════════════════════════
with T[6]:
    st.markdown("""
    <div class="sec-head">
      <div class="sec-title">Resolution of All 10 Analytical Objectives</div>
      <div class="sec-sub">Live quantitative answers computed from the active sidebar filter selection</div>
    </div>""", unsafe_allow_html=True)

    q1v = fdf["Salary_Numeric"].quantile(0.25)
    q3v = fdf["Salary_Numeric"].quantile(0.75)
    tc = fdf["Location"].value_counts()
    top_city, top_city_n = tc.index[0], int(tc.iloc[0])
    top_city_m = fdf[fdf["Location"] == top_city]["Salary_Numeric"].median()
    rm = fdf.groupby("Job_Role")["Salary_Numeric"].median().sort_values(ascending=False)
    top_role, top_role_m = rm.index[0], rm.iloc[0]
    fr_sh = (fdf["Experience_Tier"] == "Fresher (0-1 Yrs)").mean() * 100
    os_sh = (fdf["Work_Mode"] == "On-Site").mean() * 100

    obj = pd.DataFrame([
        ("1. Core Skill Demand", "Identify top technical skills", f"Top: {top_sk} ({top_sh}% share); SQL & Machine Learning also dominant.", "Top 15 Skills Bar (Tab 1)"),
        ("2. 3-Year Evolution", "Track 2023–2025 skill shifts", "GenAI +1,369% · Docker +657% · LLMs surged 2023→2025.", "3-Year Trajectory Line (Tab 1)"),
        ("3. Salary Distribution", "Measure overall pay spread", f"Mean ₹{avg_sal:.2f} · Median ₹{med_sal:.2f} · IQR ₹{q1v:.2f}–₹{q3v:.2f} LPA.", "Salary Histogram (Tab 2)"),
        ("4. Role Compensation", "Compare pay across 6 roles", f"Highest median: {top_role} @ ₹{top_role_m:.2f} LPA.", "Role Salary Box Plot (Tab 2)"),
        ("5. Regional Hubs", "Benchmark top Indian tech cities", f"Top hub: {top_city} ({top_city_n:,} postings, ₹{top_city_m:.2f} LPA median).", "City Median Bar (Tab 2)"),
        ("6. Career Multipliers", "Quantify experience pay jump", "Senior (6+ Yrs) earns 4–5× Fresher median across core roles.", "Salary & ML Predictor (Tabs 2, 8)"),
        ("7. Seniority Composition", "Check fresher vs. senior share", f"Fresher share in current filter: {fr_sh:.2f}%.", "Experience Stacked Bar (Tab 3)"),
        ("8. Workplace Flexibility", "Measure Remote/Hybrid/On-Site", f"On-Site = {os_sh:.1f}%; DS/ML Engineers lead remote/hybrid share.", "Work Mode Stacked Bar (Tab 3)"),
        ("9. Skill × Role Clusters", "Map skills to target roles", "AI/ML → Python/GenAI/LLMs; Data Engineers → AWS/SQL/Docker; Analysts → BI tools.", "Skill × Role Heatmap (Tab 4)"),
        ("10. Fresher Skill-Gap", "Find graduate readiness deficits", "Python +4.92%, SQL +4.07%, AWS +3.58% — critical deficit areas for graduates.", "Skill-Gap Grouped Bar (Tab 5)"),
    ], columns=["Objective", "What It Measures", "Live Analytical Answer", "Where to View"])

    with st.container(border=True):
        st.dataframe(obj, use_container_width=True, hide_index=True)
        explain_chart(
            "Maps all 10 academic objectives to their exact live answers (updating with your sidebar filters) and corresponding charts.",
            "Every objective from skill demand to fresher skill-gap is backed by an interactive visualization in Tabs 1–5.",
        )

# ═════════════════════════════════════════════════════════════════════════════
# TAB 8: ML Predictor & Hypothesis Testing
# ═════════════════════════════════════════════════════════════════════════════
with T[7]:
    st.markdown("""
    <div class="sec-head">
      <div class="sec-title">ML Salary Predictor, Role Readiness &amp; Hypothesis Testing</div>
      <div class="sec-sub">HistGradientBoosting regression (scikit-learn) &amp; Kruskal-Wallis H-Test (SciPy)</div>
    </div>""", unsafe_allow_html=True)

    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import OneHotEncoder
    from sklearn.compose import ColumnTransformer
    from sklearn.pipeline import Pipeline
    from sklearn.ensemble import HistGradientBoostingRegressor
    from sklearn.metrics import r2_score, mean_absolute_error
    from scipy import stats

    SKS = ["python", "sql", "machine learning", "genai", "llms", "docker",
           "aws", "data analysis", "git", "power bi", "excel", "deep learning"]

    @st.cache_resource
    def train_model(src):
        m = src[["Job_Role", "Location", "Work_Mode", "Exp_Years", "Skills_Clean", "Salary_Numeric"]].copy()
        tloc = m["Location"].value_counts().head(10).index
        m["Loc"] = np.where(m["Location"].isin(tloc), m["Location"], "Other")
        for sk in SKS:
            m[f"s_{sk}"] = m["Skills_Clean"].str.contains(sk, case=False, na=False).astype(int)
        cats = ["Job_Role", "Loc", "Work_Mode"]
        nums = ["Exp_Years"] + [f"s_{sk}" for sk in SKS]
        X, y = m[cats + nums], m["Salary_Numeric"]
        Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)
        pre = ColumnTransformer([
            ("c", OneHotEncoder(handle_unknown="ignore", sparse_output=False), cats),
            ("n", "passthrough", nums),
        ])
        pipe = Pipeline([
            ("p", pre),
            ("r", HistGradientBoostingRegressor(max_iter=120, max_depth=6, random_state=42)),
        ])
        pipe.fit(Xtr, ytr)
        pred = pipe.predict(Xte)
        return pipe, r2_score(yte, pred), mean_absolute_error(yte, pred), list(tloc)

    mdl, mdl_r2, mdl_mae, mdl_locs = train_model(df_full)

    with st.container(border=True):
        st.markdown("#### Interactive Salary Predictor")
        pc1, pc2, pc3, pc4 = st.columns(4)
        sel_role = pc1.selectbox("Job Role", sorted(df_full["Job_Role"].unique()), key="p_r")
        sel_city = pc2.selectbox("City", sorted(mdl_locs) + ["Other"], key="p_c")
        sel_mode = pc3.selectbox("Work Mode", sorted(df_full["Work_Mode"].unique()), key="p_m")
        sel_exp = pc4.slider("Experience (Years)", 0.5, 15.0, 1.0, 0.5, key="p_e")

        sel_sks = st.multiselect(
            "Select Your Technical Skills",
            [s.title() for s in SKS],
            default=["Python", "Sql"],
            key="p_s",
        )
        sel_low = {s.lower() for s in sel_sks}

        inp = {
            "Job_Role": sel_role,
            "Loc": sel_city if sel_city in mdl_locs else "Other",
            "Work_Mode": sel_mode,
            "Exp_Years": sel_exp,
        }
        for sk in SKS:
            inp[f"s_{sk}"] = 1 if sk in sel_low else 0

        pred_lpa = float(mdl.predict(pd.DataFrame([inp]))[0])
        r_med = float(df_full[df_full["Job_Role"] == sel_role]["Salary_Numeric"].median())

        mk1, mk2, mk3 = st.columns(3)
        mk1.metric("Predicted Salary", f"₹{pred_lpa:.2f} LPA", f"{pred_lpa - r_med:+.2f} vs Role Median")
        mk2.metric("Model R² Score", f"{mdl_r2:.3f}", "20% Holdout Test")
        mk3.metric("Model MAE", f"±₹{mdl_mae:.2f} LPA", "Mean Absolute Error")

    with st.container(border=True):
        st.markdown("#### Role Readiness &amp; Missing Skill Recommender")
        r25 = df_full[(df_full["Job_Role"] == sel_role) & (df_full["Year"] == 2025)]
        if len(r25) == 0:
            r25 = df_full[df_full["Job_Role"] == sel_role]
        rsk = r25["Skills_Clean"].str.split(", ").explode().value_counts()
        top8 = (rsk.head(8) / len(r25) * 100).round(1)
        matched = [sk for sk in top8.index if sk in sel_low]
        rdy = round(len(matched) / max(len(top8), 1) * 100)
        st.progress(min(rdy, 100), text=f"Readiness for {sel_role}: {rdy}% ({len(matched)} of 8 top-2025 skills matched)")
        recs = [
            {"Skill": sk.title(), "2025 Demand (%)": pct, "Status": "Have" if sk in sel_low else "Learn Next"}
            for sk, pct in top8.items()
        ]
        st.dataframe(pd.DataFrame(recs), use_container_width=True, hide_index=True)

    st.markdown("#### Kruskal-Wallis H-Test — Statistical Significance")
    st.caption("Non-parametric test evaluating whether salary distributions differ significantly across Job Roles and Work Modes.")

    rg = [g["Salary_Numeric"].values for _, g in fdf.groupby("Job_Role") if len(g) >= 5]
    mg = [g["Salary_Numeric"].values for _, g in fdf.groupby("Work_Mode") if len(g) >= 5]

    hc1, hc2 = st.columns(2)
    with hc1:
        if len(rg) >= 2:
            H, p = stats.kruskal(*rg)
            sig = "Significant (p < 0.05)" if p < 0.05 else "Not Significant"
            st.metric("Salary ~ Job Role", f"H = {H:,.1f}", f"p = {p:.2e} · {sig}")
        else:
            st.info("Select ≥ 2 Job Roles to run this test.")
    with hc2:
        if len(mg) >= 2:
            Hm, pm = stats.kruskal(*mg)
            sigm = "Significant (p < 0.05)" if pm < 0.05 else "Not Significant"
            st.metric("Salary ~ Work Mode", f"H = {Hm:,.1f}", f"p = {pm:.2e} · {sigm}")
        else:
            st.info("Select ≥ 2 Work Modes to run this test.")

# ═════════════════════════════════════════════════════════════════════════════
# TAB 9: Resume AI & Market Segmentation
# ═════════════════════════════════════════════════════════════════════════════
with T[8]:
    st.markdown("""
    <div class="sec-head">
      <div class="sec-title">Resume Skill Extractor, Role-Fit Scorer &amp; Market Segmentation</div>
      <div class="sec-sub">Extract normalized skills, rank fit across 6 tech roles, simulate upskilling, and inspect K-Means clusters</div>
    </div>""", unsafe_allow_html=True)

    from sklearn.cluster import KMeans
    from sklearn.preprocessing import StandardScaler
    from clean_data import normalize_skill_token

    rc1, rc2 = st.columns([1.05, 1], gap="medium")

    with rc1:
        with st.container(border=True):
            st.markdown("##### Paste Résumé / Bio or Upload TXT")
            upl = st.file_uploader("Upload Resume (.txt) — optional", type=["txt"], key="ru")
            default_bio = (
                "Final year B.E. CSE student at BMSCE. Built projects in Python3, MySQL, "
                "Machine Learning, Pandas, GitHub, and basic Docker. Interested in Gen AI and AWS cloud deployment."
            )
            rtext = (
                upl.read().decode("utf-8", "ignore")
                if upl
                else st.text_area("Resume / Skills Text:", value=default_bio, height=140, key="rtxt")
            )

            all_known = set(df_full["Skills_Clean"].str.split(", ").explode().dropna().unique())
            raw = re.split(r"[,/|;\n]+", rtext)
            extracted = set()
            for chunk in raw:
                tok = normalize_skill_token(chunk)
                if tok in all_known:
                    extracted.add(tok)
            lt = rtext.lower()
            for alias, canon in [
                ("gen ai", "genai"), ("generative ai", "genai"),
                ("github", "git"), ("mysql", "sql"), ("python3", "python"),
            ]:
                if alias in lt:
                    extracted.add(canon)
            for sk in all_known:
                if len(sk) >= 3 and re.search(rf"\b{re.escape(sk)}\b", lt):
                    extracted.add(sk)

            if extracted:
                st.success(f"**Extracted {len(extracted)} normalized skills:** " + ", ".join(sorted(s.title() for s in extracted)))
            else:
                st.warning("No matching skills detected — add specific technology names.")

            sim_exp = st.slider("Your Experience (Years)", 0.5, 10.0, 0.5, 0.5, key="re")
            sim_city = st.selectbox("Preferred City", sorted(mdl_locs) + ["Other"], key="rc")

    with rc2:
        with st.container(border=True):
            st.markdown("##### Role-Fit Ranking &amp; What-If Upskilling")
            rows = []
            for rn in sorted(df_full["Job_Role"].unique()):
                sub = df_full[df_full["Job_Role"] == rn]
                t10 = sub["Skills_Clean"].str.split(", ").explode().value_counts().head(10).index.tolist()
                hits = [s for s in t10 if s in extracted]
                miss = [s for s in t10 if s not in extracted]
                fit = round(len(hits) / max(len(t10), 1) * 100, 1)
                ri = {
                    "Job_Role": rn,
                    "Loc": sim_city if sim_city in mdl_locs else "Other",
                    "Work_Mode": "On-Site",
                    "Exp_Years": sim_exp,
                }
                for sk in SKS:
                    ri[f"s_{sk}"] = 1 if sk in extracted else 0
                est = float(mdl.predict(pd.DataFrame([ri]))[0])
                rows.append({
                    "Job Role": rn,
                    "Skill Match (%)": fit,
                    "Est. Salary (LPA)": round(est, 2),
                    "Top Missing Skills": ", ".join(s.title() for s in miss[:3]) or "All Covered",
                })

            fit_df = pd.DataFrame(rows).sort_values(["Skill Match (%)", "Est. Salary (LPA)"], ascending=False)
            st.dataframe(fit_df, use_container_width=True, hide_index=True)

            best_role = fit_df.iloc[0]["Job Role"]
            best_lpa = fit_df.iloc[0]["Est. Salary (LPA)"]
            boost_sk = extracted | {"aws", "docker", "genai", "llms"}
            bi = {
                "Job_Role": best_role,
                "Loc": sim_city if sim_city in mdl_locs else "Other",
                "Work_Mode": "On-Site",
                "Exp_Years": sim_exp,
            }
            for sk in SKS:
                bi[f"s_{sk}"] = 1 if sk in boost_sk else 0
            boost_lpa = float(mdl.predict(pd.DataFrame([bi]))[0])

            st.info(
                f"**What-If Simulator ({best_role}):** Adding AWS, Docker, GenAI &amp; LLMs "
                f"shifts your predicted offer from **₹{best_lpa:.2f} LPA** to **₹{boost_lpa:.2f} LPA** "
                f"({boost_lpa - best_lpa:+.2f} LPA)."
            )

            roadmap = (
                f"# Career Roadmap — {best_role}\n"
                f"- Extracted Skills: {', '.join(sorted(s.title() for s in extracted))}\n"
                f"- Best-Fit Role: {best_role} ({fit_df.iloc[0]['Skill Match (%)']}% match)\n"
                f"- Predicted Pay ({sim_city}, {sim_exp} yrs): ₹{best_lpa:.2f} LPA\n"
                f"- Priority Skills: {fit_df.iloc[0]['Top Missing Skills']}\n"
            )
            st.download_button("Download Career Roadmap (.md)", data=roadmap, file_name="career_roadmap.md", mime="text/markdown")

    with st.container(border=True):
        st.markdown("#### Unsupervised K-Means Market Segmentation (4 Clusters)")

        @st.cache_resource
        def kmeans_seg(src):
            km = src[["Salary_Numeric", "Exp_Years", "Skills_Clean", "Job_Role"]].copy()
            km["Skill_Count"] = km["Skills_Clean"].str.split(", ").str.len()
            X = StandardScaler().fit_transform(km[["Salary_Numeric", "Exp_Years", "Skill_Count"]])
            km["Cluster"] = KMeans(n_clusters=4, random_state=42, n_init=10).fit_predict(X)
            s = km.groupby("Cluster").agg(
                Postings=("Salary_Numeric", "count"),
                Avg_Salary_LPA=("Salary_Numeric", "mean"),
                Avg_Exp_Yrs=("Exp_Years", "mean"),
                Avg_Skills=("Skill_Count", "mean"),
                Dominant_Role=("Job_Role", lambda x: x.value_counts().index[0]),
            ).round(2).sort_values("Avg_Salary_LPA").reset_index(drop=True)
            s.insert(0, "Market Segment", [
                "Tier 1: Entry / Analyst",
                "Tier 2: Mid-Career Core",
                "Tier 3: Senior Engineering",
                "Tier 4: Principal AI / ML",
            ])
            return s

        st.dataframe(kmeans_seg(df_full), use_container_width=True, hide_index=True)
        explain_chart(
            "Groups all 23,200 job postings into 4 unsupervised market tiers using Salary, Experience Years, and Skill Count.",
            "Confirms 4 distinct career strata—from Entry/Analyst (~₹15.9 LPA) up to Principal AI/ML (~₹35.9 LPA).",
            details="K-Means Clustering (k = 4, StandardScaler) | Features: Salary_Numeric, Exp_Years, Skill_Count",
        )

# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer-bar">
  <strong>SkillMap Studio · Employment &amp; Skill-Gap Intelligence (2023–2025)</strong> ·
  BMSCE – CSE (Data Exploration &amp; Visualization – 23CS5PCDEV) ·
  Python · Streamlit · Pandas · Plotly · scikit-learn · SciPy
</div>
""", unsafe_allow_html=True)
