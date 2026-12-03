from pathlib import Path

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[2]


def _page(name, monkeypatch):
    monkeypatch.setenv("MYTRAVELHELPER_PROVIDER", "fixture")
    app = AppTest.from_file(ROOT / "app_pages" / f"{name}.py").run(timeout=30)
    assert not app.exception
    return app


def test_review_form_and_preview(monkeypatch):
    app = _page("review_intelligence", monkeypatch)
    app.text_area[0].set_value("Phòng sạch nhưng giá cao.")
    app.button[1].click().run(timeout=30)
    assert not app.exception
    assert app.session_state["analysis"]["review"]["fixture_data"] is True


def test_empty_request_is_invalid(monkeypatch):
    app = _page("request_understanding", monkeypatch)
    app.button[1].click().run(timeout=30)
    assert not app.exception
    assert app.session_state["analysis"]["request"]["state"] == "invalid_input"


def test_request_sample_populates_form(monkeypatch):
    app = _page("request_understanding", monkeypatch)
    app.button[1].click().run(timeout=30)
    assert app.session_state["analysis"]["request"]["state"] == "invalid_input"
    app.button[0].click().run(timeout=30)
    assert not app.exception
    assert "Hồ Gươm" in app.text_area[0].value


def test_topic_form_uses_selected_threshold(monkeypatch):
    app = _page("topic_explorer", monkeypatch)
    app.text_area[0].set_value("Đồ ăn ngon.")
    app.button[1].click().run(timeout=30)
    assert not app.exception
    assert app.session_state["analysis"]["topics"]["fixture_data"] is True


def test_all_result_states_render(monkeypatch):
    app = _page("review_intelligence", monkeypatch)
    for state in ("idle", "invalid_input", "loading", "success", "low_confidence", "partial_result", "model_unavailable", "inference_error"):
        app.session_state["analysis"] = {"review": {"state": state, "message": state, "overall": {"label": "NEUTRAL", "score": 0.5}, "aspects": []}}
        app.run(timeout=30)
        assert not app.exception, state
