"""Reusable Streamlit UI helpers delegating visual rendering to ThemeEngine."""

from __future__ import annotations

import logging
from typing import Iterable

import streamlit as st

from mytravelhelper.config import get_settings
from mytravelhelper.models.registry import ModelLoadError
from mytravelhelper.ui.state import save_result
from mytravelhelper.ui.theme import theme

logger = logging.getLogger(__name__)


def render_notice_banner(text: str, tone: str = "amber", meta: str = "") -> None:
    theme.notice_banner(text=text, tone=tone, meta=meta)


def render_hero(
    title: str,
    eyebrow: str = "Travel Editorial Intelligence Workspace · Vietnamese-first · Local Hugging Face NLP",
    subtitle: str = "",
) -> None:
    theme.hero(title=title, eyebrow=eyebrow, subtitle=subtitle)


def render_kpi_grid(items: list[tuple[str, str, str]]) -> None:
    theme.kpi_grid(items)


def render_flow_steps(steps: list[str]) -> None:
    theme.flow_steps(steps)


def render_glass_list_panel(title: str, items: list[str]) -> None:
    theme.glass_list_panel(title=title, items=items)


def render_aspect_pills(aspects: Iterable[dict]) -> None:
    theme.aspect_pills(aspects)


def render_score_bars(
    rows: Iterable[dict],
    label_keys: tuple[str, ...],
    score_keys: tuple[str, ...],
) -> None:
    theme.score_bars(rows=rows, label_keys=label_keys, score_keys=score_keys)


def run_page_analysis(page_key: str, text: str, analyzer) -> None:
    clean_text = text.strip()
    settings = get_settings()

    if not clean_text:
        save_result(page_key, {
            "state": "invalid_input",
            "message": "Vui lòng nhập nội dung trước khi phân tích.",
        })
        return

    if len(clean_text) > settings.max_input_chars:
        save_result(page_key, {
            "state": "invalid_input",
            "message": (
                f"Nội dung vượt giới hạn {settings.max_input_chars} ký tự."
            ),
        })
        return

    try:
        with st.spinner("Đang phân tích..."):
            result = analyzer(clean_text)

        if not isinstance(result, dict):
            raise TypeError("Analysis result must be a dictionary.")

        result.setdefault("state", "success")
        if result.get("kind") == "request_analysis" and result.get("needs_clarification"):
            result["state"] = "partial_result"
        elif result.get("kind") == "request_analysis" and result.get("intent", {}).get("is_unknown"):
            result["state"] = "low_confidence"
        save_result(page_key, result)

    except (NotImplementedError, ModelLoadError, MemoryError):
        save_result(page_key, {
            "state": "model_unavailable",
            "message": "Không thể tải model cục bộ. Kiểm tra kết nối, bộ nhớ rồi thử lại.",
        })

    except Exception as exc:
        logger.exception("Analysis failed: %s", type(exc).__name__)
        save_result(page_key, {
            "state": "inference_error",
            "message": "Có lỗi khi phân tích. Vui lòng thử lại.",
        })


def render_result_state(result: dict | None) -> bool:
    if not result:
        theme.notice_banner("Kết quả phân tích sẽ xuất hiện tại đây.", tone="cyan")
        return False

    state = result.get("state", "success")
    message = result.get("message", "")

    if state == "invalid_input":
        theme.notice_banner(message or "Dữ liệu đầu vào không hợp lệ.", tone="rose")
        return False

    if state == "model_unavailable":
        theme.notice_banner(message or "Model chưa sẵn sàng.", tone="amber")
        return False

    if state == "inference_error":
        theme.notice_banner(message or "Có lỗi khi phân tích.", tone="rose")
        return False

    if state == "loading":
        theme.notice_banner("Đang tải model và xử lý...", tone="cyan")
        return False

    if state == "low_confidence":
        theme.notice_banner("Confidence thấp. Cần kiểm tra kết quả.", tone="amber")

    if state == "partial_result":
        theme.notice_banner("Kết quả chưa đầy đủ, cần làm rõ thêm.", tone="amber")

    for warning in result.get("warnings", []):
        if isinstance(warning, dict):
            theme.notice_banner(str(warning.get("message", "")), tone="amber")

    elapsed = float(result.get("elapsed_ms", 0))
    if result.get("fixture_data"):
        theme.notice_banner(
            "PREVIEW DATA — Dữ liệu minh họa, không phải model inference.",
            tone="amber",
            meta=f"Elapsed: {elapsed:.1f} ms",
        )
    else:
        theme.notice_banner(
            "Inference completed",
            tone="emerald",
            meta=f"Elapsed: {elapsed:.1f} ms",
        )

    return state in {"success", "low_confidence", "partial_result"}
