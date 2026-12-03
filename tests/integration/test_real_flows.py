"""Opt-in, CPU-only verification against the three public checkpoints."""

import json
import os
from pathlib import Path

import pytest
from jsonschema import validate

from mytravelhelper.services.analysis_service import AnalysisService


pytestmark = pytest.mark.skipif(
    os.getenv("RUN_MODEL_TESTS") != "1", reason="Set RUN_MODEL_TESTS=1 for real model tests"
)

SCHEMA = json.loads(
    (Path(__file__).resolve().parents[2] / "specs/001-mytravelhelper/contracts/results.schema.json").read_text(encoding="utf-8")
)


def test_real_review_request_and_topics():
    service = AnalysisService()
    review = service.analyze_review("Phòng sạch nhưng giá hơi cao. Bữa sáng ngon, xe đưa đón bất tiện.")
    request = service.analyze_request("Tìm khách sạn gần Hồ Gươm cho hai đêm từ ngày 15 tháng 12.")
    topics = service.analyze_topics("Đồ ăn ngon, phòng nhỏ, giá hợp lý và xe buýt ở xa.")

    for result in (review, request, topics):
        validate(result, SCHEMA)
        assert not result["warnings"] or all("token" not in str(w).lower() for w in result["warnings"])

    assert review["overall_label"] == "MIXED"
    assert {row["label"] for row in review["aspects"]} >= {"POSITIVE", "NEGATIVE"}
    assert all(review["raw_input"][row["start"]:row["end"]] == row["evidence_text"] for row in review["aspects"])
    assert request["intent"]["label"] == "find_a_hotel"
    assert any(entity["text"] == "Hồ Gươm" for entity in request["entities"])
    assert len(topics["topics"]) >= 3
