"""Calm, readable travel research styling layered over existing components."""

EDITORIAL_CSS = """
:root {
  --mth-bg: #f7f5f0;
  --mth-text: #1e302e;
  --mth-muted: #52645e;
  --mth-cyan: #0c6d66;
  --mth-emerald: #236e4b;
  --mth-border: #cdd8d0;
}
html, body, .stApp {
  background: #f7f5f0 !important;
  color: #1e302e !important;
  font-family: 'Inter', sans-serif;
}
.block-container { max-width: 1100px; padding-top: 2rem !important; }
h1, h2, h3, h4 { color: #1e302e !important; }
section[data-testid="stSidebar"] {
  background: #edf1e9 !important;
  border-right: 1px solid #cdd8d0 !important;
  backdrop-filter: none !important;
}
section[data-testid="stSidebar"] [data-testid="stSidebarNavLink"] { color: #344b44 !important; }
section[data-testid="stSidebar"] [data-testid="stSidebarNavLink"][aria-current="page"] {
  background: #dceae3 !important; color: #124d46 !important;
  border: 1px solid #93b9a9 !important; box-shadow: none !important;
}
div[data-testid="stVerticalBlockBorderWrapper"], div[data-testid="stForm"],
div[data-testid="stMetric"], .mth-kpi-card, .mth-panel {
  background: #fffefa !important; border: 1px solid #cdd8d0 !important;
  box-shadow: none !important; backdrop-filter: none !important;
  border-radius: 10px !important;
}
div[data-testid="stVerticalBlockBorderWrapper"]:hover { transform: none !important; box-shadow: none !important; }
.mth-hero-title { background: none !important; -webkit-text-fill-color: #1e302e !important; color: #1e302e !important; font-size: clamp(2rem, 4vw, 2.7rem); }
.mth-eyebrow { color: #0c6d66 !important; font-weight: 700; }
.mth-hero-subtitle, .mth-card-desc, .mth-kpi-label, .mth-list { color: #52645e !important; }
.mth-kpi-value, .mth-kpi-value.cyan, .mth-kpi-value.emerald, .mth-kpi-value.amber, .mth-kpi-value.rose { color: #15574f !important; text-shadow: none !important; }
.mth-panel-title, .mth-bar-head { color: #1e302e !important; }
.mth-flow-node { background: #e8f0e9 !important; color: #254b42 !important; border: 1px solid #c3d4c8 !important; box-shadow: none !important; }
.mth-flow-arrow { color: #657b70 !important; }
.stTextArea textarea, .stTextInput input, div[data-baseweb="select"] > div {
  background: #fffefa !important; color: #1e302e !important;
  border: 1px solid #9eafa5 !important; backdrop-filter: none !important;
}
.stTextArea textarea:focus, .stTextInput input:focus, button:focus-visible, a:focus-visible {
  outline: 3px solid #0c6d66 !important; outline-offset: 2px !important;
  box-shadow: none !important;
}
.stButton > button, .stFormSubmitButton > button {
  background: #e7eee7 !important; color: #164e46 !important;
  border: 1px solid #99b8aa !important; box-shadow: none !important;
  backdrop-filter: none !important; transform: none !important;
}
.stButton > button[kind="primary"], .stFormSubmitButton > button[kind="primary"] {
  background: #0c6d66 !important; color: #fff !important; border-color: #0c6d66 !important;
}
.stFormSubmitButton > button[kind="primaryFormSubmit"] {
  background: #0c6d66 !important; color: #fff !important; border-color: #0c6d66 !important;
}
.stFormSubmitButton > button[kind="primaryFormSubmit"] p { color: #fff !important; }
.stButton > button p { color: #164e46 !important; }
.stButton > button:hover, .stFormSubmitButton > button:hover { filter: none !important; transform: none !important; box-shadow: none !important; border-color: #0c6d66 !important; }
.mth-banner, .mth-pill { box-shadow: none !important; text-shadow: none !important; backdrop-filter: none !important; }
.mth-banner.amber, .mth-pill.amber { background: #fbf1d8 !important; border-color: #d9b967 !important; color: #594318 !important; }
.mth-banner.cyan, .mth-pill.cyan, .mth-pill.neutral { background: #e1f0ed !important; border-color: #a5c8be !important; color: #15584f !important; }
.mth-banner.rose, .mth-pill.negative { background: #fae8e5 !important; border-color: #d9a8a0 !important; color: #832f2c !important; }
.mth-banner.emerald, .mth-pill.positive { background: #e4f2e8 !important; border-color: #a8caae !important; color: #1b623a !important; }
.mth-bar-track { background: #dce9e1 !important; border-color: #b4c9ba !important; }
.mth-bar-fill { background: #0c6d66 !important; }
a[data-testid="stPageLink-NavLink"] { color: #0c6d66 !important; }
@media (max-width: 700px) {
  .block-container { padding: 1rem !important; }
  .mth-flow { flex-wrap: wrap !important; }
  .mth-kpi-value { font-size: 1.25rem !important; }
  .mth-hero-title { font-size: 1.7rem !important; overflow-wrap: anywhere; }
  .mth-banner { flex-wrap: wrap; }
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { transition-duration: 0.01ms !important; animation-duration: 0.01ms !important; }
}
"""
