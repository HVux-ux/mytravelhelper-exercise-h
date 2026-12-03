import streamlit as st


def save_result(page_key: str, result: dict) -> None:
    st.session_state.setdefault("analysis", {})
    st.session_state["analysis"][page_key] = result


def get_result(page_key: str) -> dict | None:
    return st.session_state.get("analysis", {}).get(page_key)
