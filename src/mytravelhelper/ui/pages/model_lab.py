"""Model Lab Hugging Face Hub & registry page."""

from __future__ import annotations

import streamlit as st
import pandas as pd

from mytravelhelper.models.hub_search import search_models
from mytravelhelper.models.registry import get_registry
from mytravelhelper.ui.pages.base import BasePage


class ModelLabPage(BasePage):
    title = "Model Lab"
    eyebrow = "Hugging Face Hub · Local Model Registry"

    CONFIGURED_MODELS = [
        ("Vietnamese Sentiment", "text-classification", "sanvo/vietnamese-sentiment-phobert"),
        ("Multilingual NLI", "zero-shot-classification", "MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7"),
        ("Vietnamese NER", "token-classification", "NlpHUST/ner-vietnamese-electra-base"),
    ]

    def render_body(self) -> None:
        with st.form("hub_search_form"):
            query = st.text_input("Model search", placeholder="e.g., phobert, mdeberta, ner-vietnamese...")

            c1, c2, c3 = st.columns([2, 2, 2])
            with c1:
                pipeline_tag = st.selectbox(
                    "Pipeline tag",
                    [
                        "text-classification",
                        "zero-shot-classification",
                        "token-classification",
                    ],
                )
            with c2:
                sort = st.selectbox(
                    "Sort", ["downloads", "likes", "lastModified"]
                )
            with c3:
                limit = st.slider("Result limit", 1, 25, 10)

            submitted = st.form_submit_button("Search Hub", type="primary")

        if submitted:
            self.theme.notice_banner(
                "Searching public Hugging Face models; no access token is required.", tone="cyan"
            )
            try:
                rows = search_models(query, pipeline_tag, sort, limit)
                if rows:
                    st.dataframe(pd.DataFrame(rows), width="stretch", hide_index=True)
                else:
                    st.info("No models match these filters.")
            except Exception:
                st.error("Hub search is unavailable. Check the network and try again.")

        st.divider()
        st.subheader("Configured models")

        cols = st.columns(3, gap="medium")
        states = get_registry().states()
        for col, key, (name, task, model_id) in zip(cols, ("sentiment", "zero_shot", "ner"), self.CONFIGURED_MODELS):
            with col:
                with st.container(border=True):
                    st.markdown(f'<span class="mth-pill cyan">{task}</span>', unsafe_allow_html=True)
                    st.markdown(f"**{name}**")
                    st.code(model_id, language="text")
                    st.caption(f"Runtime state: {states[key]['state']}")
                    if key == "ner":
                        st.caption("Licence status: unverified on the model card.")
