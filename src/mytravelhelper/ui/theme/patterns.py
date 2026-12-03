"""OOP UI Patterns, Templates, and ThemeEngine orchestrator."""

from __future__ import annotations

import html
from dataclasses import dataclass
from typing import Iterable

import streamlit as st

from mytravelhelper.ui.theme.background import BACKGROUND_CSS, BACKGROUND_STAGE_HTML
from mytravelhelper.ui.theme.editorial import EDITORIAL_CSS
from mytravelhelper.ui.theme.surfaces import SURFACES_CSS
from mytravelhelper.ui.theme.tokens import PALETTE, TOKENS_CSS


@dataclass(frozen=True)
class HeroTemplate:
    """Page header template with eyebrow, gradient title, and optional subtitle."""

    title: str
    eyebrow: str = "Travel Editorial Intelligence Workspace · Vietnamese-first · Local Hugging Face NLP"
    subtitle: str = ""

    def render(self) -> None:
        sub_html = (
            f'<div class="mth-hero-subtitle">{html.escape(self.subtitle)}</div>'
            if self.subtitle
            else ""
        )
        st.markdown(
            f'<div class="mth-hero">'
            f'<div class="mth-eyebrow">{html.escape(self.eyebrow)}</div>'
            f'<h1 class="mth-hero-title">{html.escape(self.title)}</h1>'
            f'{sub_html}'
            f'</div>',
            unsafe_allow_html=True,
        )


@dataclass(frozen=True)
class NoticeBannerTemplate:
    """Status / feedback banner template."""

    text: str
    tone: str = "amber"
    meta: str = ""

    def render(self) -> None:
        safe_text = html.escape(self.text)
        safe_meta = (
            f'<span class="mth-mono" style="opacity:0.88;font-size:0.80rem;">{html.escape(self.meta)}</span>'
            if self.meta
            else ""
        )
        st.markdown(
            f'<div class="mth-banner {self.tone}"><span>{safe_text}</span>{safe_meta}</div>',
            unsafe_allow_html=True,
        )


@dataclass(frozen=True)
class KpiGridTemplate:
    """Multi-column glass KPI card grid template."""

    items: list[tuple[str, str, str]]

    def render(self) -> None:
        if not self.items:
            return
        cols = st.columns(len(self.items))
        for col, (label, value, tone) in zip(cols, self.items):
            with col:
                st.markdown(
                    f'<div class="mth-kpi-card">'
                    f'<div class="mth-kpi-label">{html.escape(label)}</div>'
                    f'<div class="mth-kpi-value {tone}">{html.escape(value)}</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )


@dataclass(frozen=True)
class FlowStepsTemplate:
    """Horizontal connected pipeline node pattern."""

    steps: list[str]

    def render(self) -> None:
        parts: list[str] = []
        for idx, step in enumerate(self.steps):
            parts.append(f'<span class="mth-flow-node">{html.escape(step)}</span>')
            if idx < len(self.steps) - 1:
                parts.append('<span class="mth-flow-arrow">→</span>')
        st.markdown(f'<div class="mth-flow">{"".join(parts)}</div>', unsafe_allow_html=True)


@dataclass(frozen=True)
class GlassListPanelTemplate:
    """Frosted glass card containing a structured bulleted list."""

    title: str
    items: list[str]

    def render(self) -> None:
        lis = "".join(f"<li>{html.escape(item)}</li>" for item in self.items)
        st.markdown(
            f'<div class="mth-panel">'
            f'<div class="mth-panel-title">{html.escape(self.title)}</div>'
            f'<ul class="mth-list">{lis}</ul>'
            f'</div>',
            unsafe_allow_html=True,
        )


@dataclass(frozen=True)
class AspectPillsTemplate:
    """Glowing sentiment / entity pill strip pattern."""

    aspects: Iterable[dict]

    def render(self) -> None:
        chips: list[str] = []
        for item in self.aspects:
            name = html.escape(
                str(item.get("aspect") or item.get("category") or item.get("label") or "aspect")
            )
            polarity = str(
                item.get("sentiment") or item.get("polarity") or item.get("label") or "neutral"
            ).lower()
            tone = (
                "positive"
                if any(k in polarity for k in ("pos", "tích cực", "positive"))
                else "negative"
                if any(k in polarity for k in ("neg", "tiêu cực", "negative"))
                else "neutral"
            )
            score = item.get("confidence") if item.get("confidence") is not None else item.get("score")
            score_str = f" · {float(score):.2f}" if isinstance(score, (int, float)) else ""
            chips.append(
                f'<span class="mth-pill {tone}">{name} · {html.escape(polarity)}{score_str}</span>'
            )
        if chips:
            st.markdown(f'<div class="mth-pill-row">{"".join(chips)}</div>', unsafe_allow_html=True)


@dataclass(frozen=True)
class ScoreBarsTemplate:
    """Confidence progress bar stack pattern."""

    rows: Iterable[dict]
    label_keys: tuple[str, ...]
    score_keys: tuple[str, ...]

    def render(self) -> None:
        blocks: list[str] = []
        for row in self.rows:
            label = "Unknown"
            for k in self.label_keys:
                if row.get(k) is not None:
                    label = str(row[k])
                    break
            score_val = 0.0
            for k in self.score_keys:
                if isinstance(row.get(k), (int, float)):
                    score_val = float(row[k])
                    break
            pct = max(0.0, min(100.0, score_val * 100.0 if score_val <= 1.0 else score_val))
            blocks.append(
                f'<div class="mth-bar-row">'
                f'<div class="mth-bar-head">'
                f'<span>{html.escape(label)}</span>'
                f'<span class="mth-mono" style="color:#38BDF8;">{score_val:.2f}</span>'
                f'</div>'
                f'<div class="mth-bar-track">'
                f'<div class="mth-bar-fill" style="width:{pct:.1f}%;"></div>'
                f'</div>'
                f'</div>'
            )
        if blocks:
            st.markdown("".join(blocks), unsafe_allow_html=True)


class ThemeEngine:
    """Central Midnight Slate & Animated Aurora Glassmorphism theme manager."""

    palette = PALETTE

    def compiled_css(self) -> str:
        return f"<style>{TOKENS_CSS}\n{BACKGROUND_CSS}\n{SURFACES_CSS}\n{EDITORIAL_CSS}</style>"

    def apply(self, *, with_animated_bg: bool = True) -> None:
        """Mount CSS and single animated background stage at top of page."""
        payload = self.compiled_css()
        if with_animated_bg:
            payload += BACKGROUND_STAGE_HTML
        st.markdown(payload, unsafe_allow_html=True)

    def hero(
        self,
        title: str,
        eyebrow: str = "Travel Editorial Intelligence Workspace · Vietnamese-first · Local Hugging Face NLP",
        subtitle: str = "",
    ) -> None:
        HeroTemplate(title=title, eyebrow=eyebrow, subtitle=subtitle).render()

    def notice_banner(self, text: str, tone: str = "amber", meta: str = "") -> None:
        NoticeBannerTemplate(text=text, tone=tone, meta=meta).render()

    def kpi_grid(self, items: list[tuple[str, str, str]]) -> None:
        KpiGridTemplate(items=items).render()

    def flow_steps(self, steps: list[str]) -> None:
        FlowStepsTemplate(steps=steps).render()

    def glass_list_panel(self, title: str, items: list[str]) -> None:
        GlassListPanelTemplate(title=title, items=items).render()

    def aspect_pills(self, aspects: Iterable[dict]) -> None:
        AspectPillsTemplate(aspects=aspects).render()

    def score_bars(
        self,
        rows: Iterable[dict],
        label_keys: tuple[str, ...],
        score_keys: tuple[str, ...],
    ) -> None:
        ScoreBarsTemplate(rows=rows, label_keys=label_keys, score_keys=score_keys).render()
