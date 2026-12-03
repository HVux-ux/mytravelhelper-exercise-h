"""Orchestrate real local NLP pipelines into JSON-compatible result contracts."""

from __future__ import annotations

from datetime import datetime, timezone
from time import perf_counter

from mytravelhelper.config import get_settings
from mytravelhelper.models.registry import MODELS
from mytravelhelper.pipelines.ner import extract_entities
from mytravelhelper.pipelines.sentiment import classify_sentiment
from mytravelhelper.pipelines.zero_shot import ASPECTS, INTENTS, rank_labels, shortlist_review_labels
from mytravelhelper.preprocessing.clause_splitter import split_clauses
from mytravelhelper.preprocessing.temporal_parser import parse_slots


def _stamp() -> str:
    return datetime.now(timezone.utc).isoformat()


def _language_status(text: str) -> str:
    return "supported" if any(char in text.lower() for char in "ăâđêôơưàáạảãèéẹẻẽìíịỉĩòóọỏõùúụủũỳýỵỷỹ") else "best_effort"


def _warning(code: str, message: str, degraded: bool = False) -> dict:
    return {"code": code, "message": message, "degraded": degraded}


class AnalysisService:
    def analyze_review(self, text: str) -> dict:
        started = perf_counter()
        settings = get_settings()
        clauses = split_clauses(text)
        segments = []
        aspects = []
        for index, clause in enumerate(clauses):
            label, score = classify_sentiment(clause["text"])
            segments.append({**clause, "label": label, "score": score, "low_confidence": score < settings.low_confidence_threshold})
        for index, clause in enumerate(clauses):
            label, score = segments[index]["label"], segments[index]["score"]
            ranked = rank_labels(clause["text"], shortlist_review_labels(clause["text"]), "Đoạn đánh giá này nói về {}.")
            for row in ranked:
                if row["score"] < settings.aspect_threshold:
                    continue
                aspects.append({
                    "aspect": row["label"], "display_label": row["display_label"],
                    "label": label, "score": score, "aspect_score": row["score"],
                    "evidence_text": clause["text"], "start": clause["start"],
                    "end": clause["end"], "threshold_used": settings.aspect_threshold,
                    "low_confidence": score < settings.low_confidence_threshold,
                    "sentence_index": index,
                })
        confident = {row["label"] for row in segments if not row["low_confidence"]}
        if {"POSITIVE", "NEGATIVE"} <= confident:
            overall = "MIXED"
        else:
            best = max(segments, key=lambda row: row["score"])
            overall = best["label"]
        overall_score = max(row["score"] for row in segments)
        warnings = []
        if _language_status(text) != "supported":
            warnings.append(_warning("language_unsupported", "Vietnamese model support for this input is best effort."))
        return {
            "kind": "review_analysis", "overall_label": overall,
            "overall_score": overall_score, "aggregation_method": "clause_confidence_mixed_rule",
            "language_status": _language_status(text), "model_id": MODELS["sentiment"][1],
            "segments": segments, "aspects": aspects, "warnings": warnings,
            "raw_input": text, "analyzed_span": [0, len(text)],
            "elapsed_ms": round((perf_counter()-started)*1000, 1), "created_at": _stamp(),
        }

    def analyze_request(self, text: str) -> dict:
        started = perf_counter()
        settings = get_settings()
        candidates = rank_labels(text, INTENTS, "Yêu cầu này thuộc loại: {}.", multi_label=False)
        first = candidates[0]
        margin = first["score"] - candidates[1]["score"] if len(candidates) > 1 else 1.0
        unknown = first["score"] < settings.intent_threshold or margin < settings.intent_min_margin
        intent = {
            "label": "unknown" if unknown else first["label"],
            "display_label": "Cần làm rõ" if unknown else first["display_label"],
            "score": first["score"], "candidates": candidates,
            "is_unknown": unknown, "threshold_used": settings.intent_threshold,
            "margin_used": settings.intent_min_margin,
        }
        entities = extract_entities(text)
        slots = parse_slots(text)
        places = [e for e in entities if e["entity_type"] == "LOCATION"]
        if places:
            place = max(places, key=lambda e: e["score"])
            slots["location"] = {
                "raw_phrase": place["text"], "normalized_value": None,
                "status": "extracted", "source": "ner", "confidence": place["score"],
            }
        missing = [key for key, value in slots.items() if value["status"] == "missing"]
        clarify = []
        for key, value in slots.items():
            if value["status"] == "needs_clarification":
                clarify.append({"slot": key, "question": f"Vui lòng xác nhận {key.replace('_', ' ')}: {value['raw_phrase']}.", "reason": "ambiguous_date"})
        if unknown:
            clarify.append({"slot": "intent", "question": "Bạn muốn tìm chỗ ở, đặt tour, tìm nhà hàng hay hỏi đường?", "reason": "low_confidence"})
        warnings = []
        if unknown:
            warnings.append(_warning("low_confidence", "Intent classification needs confirmation."))
        if len(text) > 600:
            warnings.append(_warning("input_truncated", "Entity extraction analyzed the first 600 characters only.", True))
        return {
            "kind": "request_analysis", "intent": intent, "entities": entities,
            "slots": slots, "missing_slots": missing, "needs_clarification": clarify,
            "language_status": _language_status(text),
            "model_ids": [MODELS["zero_shot"][1], MODELS["ner"][1]],
            "warnings": warnings, "raw_input": text, "analyzed_span": [0, len(text)],
            "elapsed_ms": round((perf_counter()-started)*1000, 1), "created_at": _stamp(),
        }

    def analyze_topics(self, text: str, threshold: float | None = None) -> dict:
        started = perf_counter()
        threshold = get_settings().topic_threshold if threshold is None else threshold
        if not 0 < threshold < 1:
            raise ValueError("Topic threshold must be between 0 and 1")
        findings = {}
        for clause in split_clauses(text):
            ranked = rank_labels(clause["text"], shortlist_review_labels(clause["text"]), "Đánh giá này đề cập đến {}.")
            for row in ranked:
                if row["label"] not in findings or row["score"] > findings[row["label"]]["score"]:
                    findings[row["label"]] = {
                        "topic": row["label"], "display_label": row["display_label"],
                        "score": row["score"], "evidence_text": clause["text"],
                        "start": clause["start"], "end": clause["end"],
                        "threshold_used": threshold, "low_confidence": row["score"] < threshold,
                    }
        rows = sorted(findings.values(), key=lambda row: row["score"], reverse=True)
        return {
            "kind": "topic_analysis", "topics": [r for r in rows if not r["low_confidence"]],
            "below_threshold": [r for r in rows if r["low_confidence"]],
            "threshold_used": threshold, "language_status": _language_status(text),
            "model_id": MODELS["zero_shot"][1], "warnings": [], "raw_input": text,
            "elapsed_ms": round((perf_counter()-started)*1000, 1), "created_at": _stamp(),
        }
