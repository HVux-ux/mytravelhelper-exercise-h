"""Overview workspace landing page."""

from __future__ import annotations

import streamlit as st
from mytravelhelper.models.registry import get_registry

from mytravelhelper.config import get_settings
from mytravelhelper.ui.pages.base import BasePage


class OverviewPage(BasePage):
    title = "MyTravelHelper"
    eyebrow = "Travel Editorial Intelligence Workspace · Vietnamese-first · Local Hugging Face NLP"
    subtitle = "Understand every journey, one sentence at a time."

    def render_body(self) -> None:
        settings = get_settings()

        a, b, c = st.columns(3, gap="medium")

        with a:
            with st.container(border=True):
                st.subheader("Review Intelligence")
                st.markdown(
                    '<div class="mth-card-desc">Analyze sentiment and aspect polarity across traveler reviews.</div>',
                    unsafe_allow_html=True,
                )
                st.page_link(
                    "app_pages/review_intelligence.py", label="Open analysis →"
                )

        with b:
            with st.container(border=True):
                st.subheader("Request Understanding")
                st.markdown(
                    '<div class="mth-card-desc">Understand travel intent and extract structured entities.</div>',
                    unsafe_allow_html=True,
                )
                st.page_link(
                    "app_pages/request_understanding.py", label="Open analysis →"
                )

        with c:
            with st.container(border=True):
                st.subheader("Topic Explorer")
                st.markdown(
                    '<div class="mth-card-desc">Discover multiple latent topics in Vietnamese travel reviews.</div>',
                    unsafe_allow_html=True,
                )
                st.page_link(
                    "app_pages/topic_explorer.py", label="Open analysis →"
                )

        st.divider()
        st.subheader("Runtime overview")

        resident = sum(item["state"] == "loaded" for item in get_registry().states().values())
        self.theme.kpi_grid([
            ("Configured NLP tasks", "3", "cyan"),
            ("Resident models", f"{resident} / {settings.max_loaded_models}", "cyan"),
            ("Inference device", "CPU", "amber"),
        ])

        if settings.provider == "fixture":
            self.theme.notice_banner(
                "Preview environment: the current provider returns sample data. No real NLP model has been loaded.",
                tone="amber",
                meta="mode: fixture",
            )

        st.subheader("Application workflow")
        self.theme.flow_steps([
            "Input",
            "Validation",
            "Local NLP",
            "JSON result",
            "Evidence-first UI",
        ])
