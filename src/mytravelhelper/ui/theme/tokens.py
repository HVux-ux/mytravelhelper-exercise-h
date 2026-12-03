"""Design tokens, color palette, typography, and root canvas styles."""

from __future__ import annotations

PALETTE = {
    "bg_deep": "#070B14",
    "bg_surface": "#0F172A",
    "glass_fill": "rgba(26, 38, 62, 0.46)",
    "glass_border": "rgba(56, 189, 248, 0.22)",
    "cyan": "#22D3EE",
    "emerald": "#10B981",
    "indigo": "#6366F1",
    "amber": "#FBBF24",
    "rose": "#FB7185",
    "text_primary": "#F8FAFC",
    "text_secondary": "#94A3B8",
}

TOKENS_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&display=swap');

:root {
    --mth-bg: #070B14;
    --mth-glass: rgba(26, 38, 62, 0.46);
    --mth-glass-strong: rgba(12, 19, 34, 0.72);
    --mth-border: rgba(56, 189, 248, 0.22);
    --mth-border-hover: rgba(34, 211, 238, 0.52);
    --mth-cyan: #22D3EE;
    --mth-emerald: #10B981;
    --mth-amber: #FBBF24;
    --mth-rose: #FB7185;
    --mth-text: #F8FAFC;
    --mth-muted: #94A3B8;
}

/* Base midnight gradient lives on .stApp so overlay layers never occlude widgets */
html, body, .stApp {
    background:
        radial-gradient(ellipse 80% 55% at 50% -10%, rgba(14, 116, 144, 0.24), transparent 70%),
        linear-gradient(165deg, #060A12 0%, #0A1120 50%, #08121E 100%) !important;
    color: var(--mth-text);
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"],
section.main {
    background: transparent !important;
}

header[data-testid="stHeader"] {
    background: transparent !important;
    border-bottom: none !important;
    box-shadow: none !important;
}

.block-container {
    position: relative;
    z-index: 2;
    padding-top: 2.65rem !important;
    padding-bottom: 3rem !important;
    max-width: 1200px;
}

h1, h2, h3, h4 {
    color: var(--mth-text) !important;
    letter-spacing: -0.02em;
}

code, pre, .mth-mono {
    font-family: 'JetBrains Mono', monospace !important;
}

hr {
    border-color: rgba(148, 163, 184, 0.16) !important;
    margin: 1.45rem 0 !important;
}
"""
