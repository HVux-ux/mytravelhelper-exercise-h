"""Animated Aurora & floating orbs ambient background stage."""

from __future__ import annotations

BACKGROUND_STAGE_HTML = (
    '<div class="mth-bg-stage" aria-hidden="true">'
    '<div class="mth-aurora-ribbon"></div>'
    '<div class="mth-orb mth-orb-cyan"></div>'
    '<div class="mth-orb mth-orb-emerald"></div>'
    '<div class="mth-orb mth-orb-indigo"></div>'
    '<div class="mth-grid-drift"></div>'
    '</div>'
)

BACKGROUND_CSS = """
/* Transparent ambient animation stage; base gradient stays on .stApp */
.mth-bg-stage {
    position: fixed;
    inset: 0;
    z-index: 0;
    pointer-events: none;
    overflow: hidden;
    background: transparent !important;
}

.mth-aurora-ribbon {
    position: absolute;
    inset: -35%;
    background: conic-gradient(
        from 110deg at 50% 50%,
        rgba(34, 211, 238, 0.00) 0deg,
        rgba(34, 211, 238, 0.16) 65deg,
        rgba(16, 185, 129, 0.15) 145deg,
        rgba(99, 102, 241, 0.14) 220deg,
        rgba(56, 189, 248, 0.12) 295deg,
        rgba(34, 211, 238, 0.00) 360deg
    );
    filter: blur(72px);
    animation: mthAuroraSpin 26s linear infinite;
    will-change: transform;
}

.mth-orb {
    position: absolute;
    border-radius: 9999px;
    filter: blur(68px);
    will-change: transform, opacity;
}

.mth-orb-cyan {
    width: 520px;
    height: 520px;
    top: -110px;
    left: 14%;
    background: radial-gradient(circle, rgba(34, 211, 238, 0.28) 0%, rgba(34, 211, 238, 0) 70%);
    animation: mthDriftCyan 15s ease-in-out infinite alternate;
}

.mth-orb-emerald {
    width: 480px;
    height: 480px;
    top: 24%;
    right: 6%;
    background: radial-gradient(circle, rgba(16, 185, 129, 0.25) 0%, rgba(16, 185, 129, 0) 70%);
    animation: mthDriftEmerald 19s ease-in-out infinite alternate;
}

.mth-orb-indigo {
    width: 560px;
    height: 560px;
    bottom: -160px;
    left: 34%;
    background: radial-gradient(circle, rgba(99, 102, 241, 0.24) 0%, rgba(56, 189, 248, 0.10) 45%, transparent 72%);
    animation: mthDriftIndigo 22s ease-in-out infinite alternate;
}

.mth-grid-drift {
    position: absolute;
    inset: -64px;
    background-image:
        linear-gradient(to right, rgba(148, 163, 184, 0.05) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(148, 163, 184, 0.05) 1px, transparent 1px);
    background-size: 56px 56px;
    mask-image: radial-gradient(ellipse 75% 70% at 50% 42%, #000 35%, transparent 100%);
    -webkit-mask-image: radial-gradient(ellipse 75% 70% at 50% 42%, #000 35%, transparent 100%);
    animation: mthGridPan 22s linear infinite;
}

@keyframes mthAuroraSpin {
    0%   { transform: rotate(0deg) scale(1.02); }
    50%  { transform: rotate(180deg) scale(1.08); }
    100% { transform: rotate(360deg) scale(1.02); }
}

@keyframes mthDriftCyan {
    0%   { transform: translate3d(0px, 0px, 0) scale(1); opacity: 0.78; }
    50%  { transform: translate3d(90px, 55px, 0) scale(1.14); opacity: 1; }
    100% { transform: translate3d(-45px, 110px, 0) scale(0.95); opacity: 0.82; }
}

@keyframes mthDriftEmerald {
    0%   { transform: translate3d(0px, 0px, 0) scale(0.96); opacity: 0.75; }
    50%  { transform: translate3d(-110px, -45px, 0) scale(1.12); opacity: 0.98; }
    100% { transform: translate3d(-40px, 85px, 0) scale(1.04); opacity: 0.80; }
}

@keyframes mthDriftIndigo {
    0%   { transform: translate3d(-60px, 0px, 0) scale(1); opacity: 0.72; }
    50%  { transform: translate3d(75px, -70px, 0) scale(1.15); opacity: 0.95; }
    100% { transform: translate3d(120px, -20px, 0) scale(0.98); opacity: 0.78; }
}

@keyframes mthGridPan {
    0%   { transform: translate3d(0, 0, 0); }
    100% { transform: translate3d(56px, 56px, 0); }
}

@media (prefers-reduced-motion: reduce) {
    .mth-aurora-ribbon, .mth-orb, .mth-grid-drift {
        animation: none !important;
    }
}
"""
