"""Glassmorphism surface, navigation, form, and widget styles."""

from __future__ import annotations

SURFACES_CSS = """
/* Frosted Sidebar */
section[data-testid="stSidebar"] {
    position: relative;
    z-index: 3;
    background: linear-gradient(180deg, rgba(11, 19, 35, 0.86) 0%, rgba(7, 11, 20, 0.92) 100%) !important;
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border-right: 1px solid rgba(56, 189, 248, 0.16);
}

section[data-testid="stSidebar"] [data-testid="stSidebarNavLink"] {
    border-radius: 10px;
    margin: 2px 8px;
    padding: 0.52rem 0.78rem;
    color: var(--mth-muted);
    transition: all 0.2s ease;
}

section[data-testid="stSidebar"] [data-testid="stSidebarNavLink"]:hover {
    background: rgba(34, 211, 238, 0.12);
    color: var(--mth-text);
}

section[data-testid="stSidebar"] [data-testid="stSidebarNavLink"][aria-current="page"] {
    background: linear-gradient(90deg, rgba(34, 211, 238, 0.26) 0%, rgba(16, 185, 129, 0.12) 100%);
    border: 1px solid rgba(34, 211, 238, 0.38);
    color: #FFFFFF;
    font-weight: 600;
    box-shadow: 0 4px 18px rgba(34, 211, 238, 0.14);
}

/* Frosted Glassmorphism Cards & Forms */
div[data-testid="stVerticalBlockBorderWrapper"],
div[data-testid="stForm"] {
    background: linear-gradient(145deg, rgba(26, 38, 62, 0.46), rgba(12, 19, 34, 0.68)) !important;
    backdrop-filter: blur(18px) saturate(135%);
    -webkit-backdrop-filter: blur(18px) saturate(135%);
    border: 1px solid rgba(56, 189, 248, 0.22) !important;
    border-radius: 16px !important;
    box-shadow: 0 12px 34px rgba(2, 6, 23, 0.48), inset 0 1px 0 rgba(255, 255, 255, 0.08);
    transition: transform 0.22s ease, border-color 0.22s ease, box-shadow 0.22s ease;
}

div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: translateY(-2px);
    border-color: rgba(34, 211, 238, 0.52) !important;
    box-shadow: 0 16px 40px rgba(6, 182, 212, 0.18), inset 0 1px 0 rgba(255, 255, 255, 0.12);
}

.mth-card-desc {
    font-size: 0.90rem;
    line-height: 1.5;
    color: #94A3B8;
    min-height: 2.75rem;
    margin-bottom: 0.35rem;
}

/* Page links inside cards */
a[data-testid="stPageLink-NavLink"] {
    color: #38BDF8 !important;
    font-weight: 500 !important;
    font-size: 0.88rem !important;
    padding: 0.25rem 0 !important;
    transition: color 0.18s ease, transform 0.18s ease;
}

a[data-testid="stPageLink-NavLink"]:hover {
    color: #67E8F9 !important;
    transform: translateX(3px);
}

/* Inputs & TextAreas */
.stTextArea textarea,
.stTextInput input,
div[data-baseweb="select"] > div {
    background: rgba(11, 18, 32, 0.78) !important;
    backdrop-filter: blur(12px);
    border: 1px solid rgba(148, 163, 184, 0.22) !important;
    border-radius: 12px !important;
    color: var(--mth-text) !important;
}

.stTextArea textarea:focus,
.stTextInput input:focus {
    border-color: var(--mth-cyan) !important;
    box-shadow: 0 0 0 2px rgba(34, 211, 238, 0.25) !important;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    border-radius: 11px !important;
    font-weight: 600 !important;
    padding: 0.5rem 1.15rem !important;
    border: 1px solid rgba(34, 211, 238, 0.36) !important;
    background: linear-gradient(135deg, rgba(34, 211, 238, 0.18), rgba(16, 185, 129, 0.14)) !important;
    color: #E0F2FE !important;
    backdrop-filter: blur(10px);
    transition: all 0.2s ease !important;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    border-color: var(--mth-cyan) !important;
    background: linear-gradient(135deg, rgba(34, 211, 238, 0.30), rgba(16, 185, 129, 0.24)) !important;
    color: #FFFFFF !important;
    transform: translateY(-1px);
    box-shadow: 0 6px 20px rgba(34, 211, 238, 0.24);
}

.stButton > button[kind="primary"],
.stFormSubmitButton > button[kind="primary"] {
    background: linear-gradient(135deg, #22D3EE 0%, #10B981 100%) !important;
    color: #042F2E !important;
    border: none !important;
}

.stButton > button[kind="primary"]:hover,
.stFormSubmitButton > button[kind="primary"]:hover {
    filter: brightness(1.07);
    color: #022C22 !important;
    box-shadow: 0 8px 24px rgba(34, 211, 238, 0.34);
}

/* Native Metrics & Dataframes */
div[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(26, 38, 62, 0.48), rgba(12, 19, 34, 0.70));
    border: 1px solid rgba(56, 189, 248, 0.22);
    border-radius: 15px;
    padding: 0.95rem 1.15rem;
    backdrop-filter: blur(16px);
}

div[data-testid="stDataFrame"] {
    border: 1px solid rgba(148, 163, 184, 0.20);
    border-radius: 14px;
    overflow: hidden;
    backdrop-filter: blur(12px);
}

/* Hero Template */
.mth-hero {
    padding: 0.15rem 0 1.2rem 0;
}

.mth-eyebrow {
    font-size: 0.78rem;
    font-weight: 500;
    letter-spacing: 0.05em;
    color: #7DD3FC;
    margin-bottom: 0.42rem;
}

.mth-hero-title {
    font-size: 2.25rem;
    font-weight: 700;
    line-height: 1.15;
    margin: 0;
    background: linear-gradient(95deg, #FFFFFF 0%, #BAE6FD 55%, #6EE7B7 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.mth-hero-subtitle {
    font-size: 1.15rem;
    font-weight: 600;
    color: #E2E8F0;
    margin-top: 0.72rem;
}

/* KPI Grid Template */
.mth-kpi-card {
    background: linear-gradient(145deg, rgba(26, 38, 62, 0.46), rgba(12, 19, 34, 0.70));
    backdrop-filter: blur(16px) saturate(130%);
    -webkit-backdrop-filter: blur(16px) saturate(130%);
    border: 1px solid rgba(56, 189, 248, 0.20);
    border-radius: 15px;
    padding: 0.95rem 1.15rem;
    box-shadow: 0 8px 26px rgba(2, 6, 23, 0.36);
}

.mth-kpi-label {
    font-size: 0.80rem;
    color: #94A3B8;
    margin-bottom: 0.35rem;
}

.mth-kpi-value {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.72rem;
    font-weight: 700;
    line-height: 1.15;
}

.mth-kpi-value.cyan { color: #38BDF8; text-shadow: 0 0 18px rgba(56, 189, 248, 0.38); }
.mth-kpi-value.emerald { color: #34D399; text-shadow: 0 0 18px rgba(52, 211, 153, 0.38); }
.mth-kpi-value.amber { color: #FBBF24; text-shadow: 0 0 18px rgba(251, 191, 36, 0.34); }
.mth-kpi-value.rose { color: #FB7185; text-shadow: 0 0 18px rgba(251, 113, 133, 0.34); }

/* Glass Panel & Workflow Nodes */
.mth-panel {
    background: linear-gradient(145deg, rgba(26, 38, 62, 0.46), rgba(12, 19, 34, 0.70));
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(56, 189, 248, 0.20);
    border-radius: 16px;
    padding: 1.15rem 1.3rem;
    margin-bottom: 0.85rem;
}

.mth-panel-title {
    font-size: 1.02rem;
    font-weight: 600;
    color: #F8FAFC;
    margin-bottom: 0.65rem;
}

.mth-list {
    margin: 0;
    padding-left: 1.15rem;
    color: #CBD5E1;
    font-size: 0.90rem;
    line-height: 1.65;
}

.mth-flow {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.55rem;
    margin: 0.4rem 0 0.8rem 0;
}

.mth-flow-node {
    padding: 0.45rem 0.88rem;
    border-radius: 10px;
    background: rgba(15, 23, 42, 0.68);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(56, 189, 248, 0.28);
    color: #E0F2FE;
    font-size: 0.84rem;
    font-weight: 500;
    transition: border-color 0.2s ease, transform 0.2s ease;
}

.mth-flow-node:hover {
    border-color: #22D3EE;
    transform: translateY(-1px);
}

.mth-flow-arrow {
    color: #38BDF8;
    font-weight: 700;
}

/* Pills & Progress Bars */
.mth-pill-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.48rem;
    margin: 0.45rem 0 0.75rem 0;
}

.mth-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.38rem;
    padding: 0.30rem 0.76rem;
    border-radius: 999px;
    font-size: 0.81rem;
    font-weight: 500;
    backdrop-filter: blur(8px);
}

.mth-pill.positive {
    background: rgba(16, 185, 129, 0.18);
    color: #34D399;
    border: 1px solid rgba(52, 211, 153, 0.40);
}

.mth-pill.negative {
    background: rgba(244, 63, 94, 0.18);
    color: #FB7185;
    border: 1px solid rgba(251, 113, 133, 0.40);
}

.mth-pill.neutral, .mth-pill.cyan {
    background: rgba(56, 189, 248, 0.16);
    color: #38BDF8;
    border: 1px solid rgba(56, 189, 248, 0.36);
}

.mth-pill.amber {
    background: rgba(245, 158, 11, 0.18);
    color: #FBBF24;
    border: 1px solid rgba(251, 191, 36, 0.38);
}

.mth-bar-row {
    margin-bottom: 0.68rem;
}

.mth-bar-head {
    display: flex;
    justify-content: space-between;
    font-size: 0.86rem;
    color: #E2E8F0;
    margin-bottom: 0.25rem;
}

.mth-bar-track {
    width: 100%;
    height: 8px;
    border-radius: 999px;
    background: rgba(15, 23, 42, 0.78);
    border: 1px solid rgba(148, 163, 184, 0.18);
    overflow: hidden;
}

.mth-bar-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #22D3EE 0%, #10B981 100%);
}

/* Status Banners */
.mth-banner {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
    padding: 0.78rem 1.05rem;
    border-radius: 12px;
    font-size: 0.88rem;
    margin: 0.65rem 0 1rem 0;
    backdrop-filter: blur(14px);
}

.mth-banner.amber {
    background: rgba(245, 158, 11, 0.14);
    border: 1px solid rgba(251, 191, 36, 0.38);
    color: #FDE68A;
}

.mth-banner.cyan {
    background: rgba(34, 211, 238, 0.13);
    border: 1px solid rgba(34, 211, 238, 0.34);
    color: #BAE6FD;
}

.mth-banner.rose {
    background: rgba(244, 63, 94, 0.14);
    border: 1px solid rgba(251, 113, 133, 0.40);
    color: #FECDD3;
}

.mth-banner.emerald {
    background: rgba(16, 185, 129, 0.14);
    border: 1px solid rgba(52, 211, 153, 0.38);
    color: #A7F3D0;
}

.mth-status-dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    margin-right: 6px;
    background: #94A3B8;
}

.mth-status-dot.ready {
    background: #10B981;
    box-shadow: 0 0 8px #10B981;
}
"""
