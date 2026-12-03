"""Methodology architecture & limitations page."""

from __future__ import annotations

import streamlit as st

from mytravelhelper.ui.pages.base import BasePage


class MethodologyPage(BasePage):
    title = "Methodology"
    eyebrow = "Architecture · Model selection · Limitations"

    PIPELINE_STEPS = [
        "Streamlit UI",
        "Input validation",
        "Analysis service",
        "Model registry",
        "Local Transformers pipelines",
        "Structured JSON results",
    ]

    CORE_PRINCIPLES = [
        "Local CPU inference with public Hugging Face models.",
        "No paid inference API in the core application.",
        "Model scores are not calibrated probabilities.",
        "Extracted entities are candidates, not verified facts.",
        "User text is not sent to external inference providers.",
    ]

    KNOWN_LIMITATIONS = [
        "Vietnamese sentiment may have travel-domain bias.",
        "Zero-shot scores depend on candidate-label wording.",
        "Explicit travel words shortlist aspect/topic labels for CPU speed; unfamiliar wording may fall back to all labels.",
        "NER may not identify all temporal travel slots.",
        "The Vietnamese NER model licence requires verification.",
    ]

    def render_body(self) -> None:
        st.subheader("Processing architecture")
        self.theme.flow_steps(self.PIPELINE_STEPS)

        left, right = st.columns(2, gap="medium")

        with left:
            self.theme.glass_list_panel("Core principles", self.CORE_PRINCIPLES)

        with right:
            self.theme.glass_list_panel("Known limitations", self.KNOWN_LIMITATIONS)

        self.theme.notice_banner(
            "First use requires an internet connection to download public weights. Cached models can subsequently run offline.",
            tone="cyan",
            meta="offline-ready cache",
        )
