"""Topic Explorer multi-label zero-shot page."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from mytravelhelper.config import get_settings
from mytravelhelper.services.factory import get_analysis_provider
from mytravelhelper.ui.components import render_result_state, run_page_analysis
from mytravelhelper.ui.pages.base import BasePage
from mytravelhelper.ui.state import get_result


class TopicExplorerPage(BasePage):
    title = "Topic Explorer"
    eyebrow = "Multi-label Zero-Shot Review Topic Detection"

    SAMPLE = (
        "Đồ ăn ngon, phòng hơi nhỏ, giá hợp lý "
        "và trạm xe buýt ở khá xa."
    )

    def render_body(self) -> None:
        settings = get_settings()

        if st.button("Insert sample review"):
            st.session_state["topic_input"] = self.SAMPLE

        with st.form("topic_form"):
            text = st.text_area(
                "Review text", height=150, key="topic_input"
            )

            threshold = st.slider(
                "Topic threshold",
                min_value=0.1,
                max_value=0.95,
                value=settings.topic_threshold,
                step=0.05,
            )

            submitted = st.form_submit_button(
                "Detect topics", type="primary"
            )

        if submitted:
            provider = get_analysis_provider()
            run_page_analysis("topics", text, lambda value: provider.analyze_topics(value, threshold=threshold))

        result = get_result("topics")

        if render_result_state(result):
            st.caption(
                f"Threshold used: {result.get('threshold_used', threshold)}"
            )
            st.caption("Multiple topics may apply. Scores are model outputs, not calibrated probabilities.")

            topics = result.get("topics", [])

            if topics:
                with st.container(border=True):
                    self.theme.score_bars(
                        topics,
                        label_keys=("topic", "label", "name"),
                        score_keys=("score", "confidence", "probability"),
                    )
                st.dataframe(
                    pd.DataFrame(topics),
                    width="stretch",
                    hide_index=True,
                )
            else:
                self.theme.notice_banner("No topic exceeded the threshold.", tone="cyan")
