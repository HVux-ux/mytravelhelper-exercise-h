from datetime import date
from pathlib import Path
import json
from jsonschema import validate

from mytravelhelper.models.registry import ModelRegistry
from mytravelhelper.pipelines.zero_shot import ASPECTS, shortlist_review_labels
from mytravelhelper.preprocessing.clause_splitter import split_clauses
from mytravelhelper.preprocessing.temporal_parser import parse_slots
from mytravelhelper.services.analysis_service import AnalysisService


def test_clause_offsets_are_original_text():
    text = "Phòng sạch nhưng giá cao. Đồ ăn ngon!"
    clauses = split_clauses(text)
    assert [row["text"] for row in clauses] == ["Phòng sạch", "giá cao", "Đồ ăn ngon"]
    assert all(text[row["start"]:row["end"]] == row["text"] for row in clauses)


def test_comma_separates_distinct_review_aspects():
    text = "Bữa sáng ngon, xe đưa đón khá bất tiện."
    clauses = split_clauses(text)
    assert [row["text"] for row in clauses] == ["Bữa sáng ngon", "xe đưa đón khá bất tiện"]
    assert all(text[row["start"]:row["end"]] == row["text"] for row in clauses)


def test_temporal_slots_and_ambiguity():
    slots = parse_slots("Đi 2 người ngày 15/12/2026 trong hai đêm dưới 3 triệu", today=date(2026, 12, 3))
    assert slots["start_date"]["normalized_value"] == "2026-12-15"
    assert slots["duration_nights"]["normalized_value"] == 2
    assert slots["party_size"]["normalized_value"] == 2
    assert slots["budget"]["normalized_value"] == 3_000_000
    assert parse_slots("Ngày 31/02/2026", today=date(2026, 12, 3))["start_date"]["status"] == "needs_clarification"
    assert parse_slots("Ngày 15 tháng 12", today=date(2026, 12, 3))["start_date"]["status"] == "needs_clarification"


def test_review_shortlist_and_fallback():
    assert set(shortlist_review_labels("Phòng sạch và nhân viên tốt")) == {"accommodation", "cleanliness", "service"}
    assert set(shortlist_review_labels("Trải nghiệm thú vị")) == set(ASPECTS)


def test_registry_eviction():
    registry = ModelRegistry(max_loaded=1, loader=lambda task, model: object())
    registry.get("sentiment")
    registry.get("ner")
    assert registry.states()["sentiment"]["state"] == "not_loaded"
    assert registry.states()["ner"]["state"] == "loaded"


def test_service_contract_and_evidence(monkeypatch):
    import mytravelhelper.services.analysis_service as module

    monkeypatch.setattr(module, "classify_sentiment", lambda value: ("NEGATIVE", 0.9) if "cao" in value else ("POSITIVE", 0.9))
    def fake_rank(value, labels, template, multi_label=True):
        if labels is module.INTENTS:
            return [
                {"label": "find_a_hotel", "display_label": "tìm khách sạn", "score": 0.8},
                {"label": "other", "display_label": "việc khác", "score": 0.1},
            ]
        return [{"label": "price", "display_label": "giá cả", "score": 0.8}]

    monkeypatch.setattr(module, "rank_labels", fake_rank)
    monkeypatch.setattr(module, "extract_entities", lambda value: [{
        "text": "Hà Nội", "entity_type": "LOCATION", "raw_label": "LOC", "score": 0.9,
        "start": value.index("Hà Nội"), "end": value.index("Hà Nội") + 6,
        "normalized_value": None, "normalization_status": "extracted",
    }])
    service = AnalysisService()
    text = "Phòng sạch nhưng giá cao."
    review = service.analyze_review(text)
    assert review["kind"] == "review_analysis"
    assert review["overall_label"] == "MIXED"
    assert all(text[row["start"]:row["end"]] == row["evidence_text"] for row in review["aspects"])
    topic = service.analyze_topics(text)
    assert topic["kind"] == "topic_analysis" and topic["topics"]
    request = service.analyze_request("Tìm khách sạn ở Hà Nội ngày 15/12/2026")
    assert request["slots"]["location"]["raw_phrase"] == "Hà Nội"
    schema = json.loads((Path(__file__).resolve().parents[2] / "specs/001-mytravelhelper/contracts/results.schema.json").read_text(encoding="utf-8"))
    for result in (review, topic, request):
        validate(result, schema)
