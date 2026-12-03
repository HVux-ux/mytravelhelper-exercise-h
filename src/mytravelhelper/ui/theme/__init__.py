"""Modular Midnight Slate & Animated Aurora Glassmorphism theme package."""

from mytravelhelper.ui.theme.patterns import (
    AspectPillsTemplate,
    FlowStepsTemplate,
    GlassListPanelTemplate,
    HeroTemplate,
    KpiGridTemplate,
    NoticeBannerTemplate,
    ScoreBarsTemplate,
    ThemeEngine,
)
from mytravelhelper.ui.theme.tokens import PALETTE

theme = ThemeEngine()


def inject_glass_theme(*, with_animated_bg: bool = False) -> None:
    """Backward-compatible helper; CSS-only by default so stage is never duplicated."""
    theme.apply(with_animated_bg=with_animated_bg)


__all__ = [
    "AspectPillsTemplate",
    "FlowStepsTemplate",
    "GlassListPanelTemplate",
    "HeroTemplate",
    "KpiGridTemplate",
    "NoticeBannerTemplate",
    "PALETTE",
    "ScoreBarsTemplate",
    "ThemeEngine",
    "inject_glass_theme",
    "theme",
]
