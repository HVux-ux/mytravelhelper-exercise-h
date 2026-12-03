"""Request Understanding intent & NER page."""

from __future__ import annotations

import html
import pandas as pd
import streamlit as st

from mytravelhelper.services.factory import get_analysis_provider
from mytravelhelper.ui.components import render_result_state, run_page_analysis
from mytravelhelper.ui.pages.base import BasePage
from mytravelhelper.ui.state import get_result


class RequestUnderstandingPage(BasePage):
    title = "Request Understanding"
    eyebrow = "Intent Classification · NER · Travel Slot Parsing"

    SAMPLE = (
        "Tìm giúp tôi khách sạn gần Hồ Gươm "
        "cho hai đêm từ ngày 15 tháng 12."
    )

    def render_body(self) -> None:
        if st.button("Insert sample request"):
            st.session_state["request_input"] = self.SAMPLE

        with st.form("request_form"):
            text = st.text_area(
                "Travel request",
                height=150,
                key="request_input",
                placeholder="Bạn cần hỗ trợ điều gì?",
            )
            submitted = st.form_submit_button(
                "Understand request", type="primary"
            )

        if submitted:
            provider = get_analysis_provider()
            run_page_analysis("request", text, provider.analyze_request)

        result = get_result("request")

        if render_result_state(result):
            intent = result.get("intent", {})

            st.subheader("Predicted intent")
            self.theme.kpi_grid([
                ("Intent label", str(intent.get("display_label", "Unknown")), "emerald"),
                ("Confidence score", f"{float(intent.get('score', 0)):.2f}", "cyan"),
            ])

            st.subheader("Extracted entities")
            entities = result.get("entities", [])

            if entities:
                pills = []
                for ent in entities:
                    val = html.escape(str(ent.get("text") or ent.get("word") or ent.get("value") or ""))
                    tag = html.escape(str(ent.get("entity_type") or ent.get("label") or ent.get("entity_group") or "ENT"))
                    pills.append(f'<span class="mth-pill cyan"><strong>{val}</strong> · {tag}</span>')
                st.markdown(f'<div class="mth-pill-row">{"".join(pills)}</div>', unsafe_allow_html=True)
                st.data_editor(pd.DataFrame(entities), width="stretch", hide_index=True, key="request_entities_editor", disabled=["entity_type", "raw_label", "score", "start", "end", "normalization_status"])
            else:
                self.theme.notice_banner("No entities extracted.", tone="cyan")

            st.subheader("Travel slots")
            with st.container(border=True):
                slots = result.get("slots", {})
                st.data_editor(pd.DataFrame([{"slot": key, **value} for key, value in slots.items()]), width="stretch", hide_index=True, key="request_slots_editor", disabled=["slot", "status", "source", "confidence"])
                st.caption("Edit raw or normalized values to correct candidates; edits stay in this session and do not rerun inference. Locations are unverified.")

            for item in result.get("needs_clarification", []):
                self.theme.notice_banner(item.get("question", str(item)) if isinstance(item, dict) else str(item), tone="amber")
