"""Review Intelligence analysis page."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from mytravelhelper.services.factory import get_analysis_provider
from mytravelhelper.ui.components import render_result_state, run_page_analysis
from mytravelhelper.ui.pages.base import BasePage
from mytravelhelper.ui.state import get_result


class ReviewIntelligencePage(BasePage):
    title = "Review Intelligence"
    eyebrow = "Sentiment Classification · Aspect-based Analysis"

    SAMPLE = (
        "Phòng sạch và nhân viên thân thiện, nhưng giá hơi cao. "
        "Bữa sáng ngon, xe đưa đón khá bất tiện."
    )

    def render_body(self) -> None:
        if st.button("Insert sample review"):
            st.session_state["review_input"] = self.SAMPLE

        with st.form("review_form"):
            text = st.text_area(
                "Travel review",
                height=180,
                key="review_input",
                placeholder="Nhập đánh giá chuyến đi...",
            )
            submitted = st.form_submit_button("Analyze review", type="primary")

        if submitted:
            provider = get_analysis_provider()
            run_page_analysis("review", text, provider.analyze_review)

        result = get_result("review")

        if render_result_state(result):
            label = str(result.get("overall_label", result.get("overall", {}).get("label", "Unknown")))
            score = float(result.get("overall_score", result.get("overall", {}).get("score", 0)))
            tone = (
                "emerald"
                if any(k in label.lower() for k in ("pos", "tích cực"))
                else "rose"
                if any(k in label.lower() for k in ("neg", "tiêu cực"))
                else "cyan"
            )

            self.theme.kpi_grid([
                ("Overall sentiment", label, tone),
                ("Confidence score", f"{score:.2f}", "cyan"),
            ])
            st.caption(f"Model: {result.get('model_id', 'preview')} · Language support: {result.get('language_status', 'preview')}")

            st.subheader("Aspect analysis")
            aspects = result.get("aspects", [])

            if aspects:
                self.theme.aspect_pills(aspects)
                st.dataframe(
                    pd.DataFrame(aspects),
                    width="stretch",
                    hide_index=True,
                )
            else:
                self.theme.notice_banner("No aspect findings.", tone="cyan")

            with st.expander("Review clauses and model limitations"):
                st.dataframe(pd.DataFrame(result.get("segments", [])), width="stretch", hide_index=True)
                st.caption("Scores are model outputs, not calibrated probabilities. Aspect polarity follows the evidence clause.")
