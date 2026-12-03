"""Development-only fixtures. These are NOT real model predictions."""


class FixtureProvider:
    def analyze_review(self, text: str) -> dict:
        return {
            "state": "success",
            "fixture_data": True,
            "model_ids": ["FIXTURE_ONLY"],
            "elapsed_ms": 24.0,
            "overall": {"label": "MIXED", "score": 0.84},
            "aspects": [
                {
                    "aspect": "Accommodation",
                    "label": "POSITIVE",
                    "score": 0.95,
                    "evidence_text": "Phòng sạch",
                },
                {
                    "aspect": "Service",
                    "label": "POSITIVE",
                    "score": 0.92,
                    "evidence_text": "nhân viên thân thiện",
                },
                {
                    "aspect": "Price",
                    "label": "NEGATIVE",
                    "score": 0.88,
                    "evidence_text": "giá hơi cao",
                },
                {
                    "aspect": "Food",
                    "label": "POSITIVE",
                    "score": 0.91,
                    "evidence_text": "Bữa sáng ngon",
                },
                {
                    "aspect": "Transportation",
                    "label": "NEGATIVE",
                    "score": 0.87,
                    "evidence_text": "xe đưa đón khá bất tiện",
                },
            ],
            "warnings": [],
        }

    def analyze_request(self, text: str) -> dict:
        location = "Hồ Gươm"
        start = text.find(location)

        entities = []
        if start >= 0:
            entities.append({
                "text": location,
                "entity_type": "LOCATION",
                "score": 0.94,
                "start": start,
                "end": start + len(location),
            })

        return {
            "state": "partial_result",
            "fixture_data": True,
            "model_ids": ["FIXTURE_ONLY"],
            "elapsed_ms": 18.0,
            "intent": {
                "label": "find_hotel",
                "display_label": "Tìm khách sạn",
                "score": 0.89,
                "is_unknown": False,
            },
            "entities": entities,
            "slots": {
                "location": {
                    "raw_phrase": location,
                    "normalized_value": None,
                    "status": "extracted",
                },
                "start_date": {
                    "raw_phrase": "ngày 15 tháng 12",
                    "normalized_value": None,
                    "status": "needs_clarification",
                },
                "duration_nights": {
                    "raw_phrase": "hai đêm",
                    "normalized_value": 2,
                    "status": "normalized",
                },
                "party_size": {
                    "raw_phrase": None,
                    "normalized_value": None,
                    "status": "missing",
                },
            },
            "missing_slots": ["party_size"],
            "needs_clarification": [
                "Vui lòng xác nhận năm khởi hành.",
                "Bạn đi bao nhiêu người?",
            ],
            "warnings": [],
        }

    def analyze_topics(self, text: str, threshold: float | None = None) -> dict:
        return {
            "state": "success",
            "fixture_data": True,
            "model_ids": ["FIXTURE_ONLY"],
            "elapsed_ms": 20.0,
            "threshold_used": 0.50,
            "topics": [
                {
                    "topic": "food",
                    "display_label": "Food",
                    "score": 0.95,
                    "evidence_text": "Đồ ăn ngon",
                },
                {
                    "topic": "accommodation",
                    "display_label": "Accommodation",
                    "score": 0.91,
                    "evidence_text": "phòng hơi nhỏ",
                },
                {
                    "topic": "price",
                    "display_label": "Price",
                    "score": 0.88,
                    "evidence_text": "giá hợp lý",
                },
                {
                    "topic": "transportation",
                    "display_label": "Transportation",
                    "score": 0.86,
                    "evidence_text": "trạm xe buýt ở khá xa",
                },
            ],
            "below_threshold": [],
            "warnings": [],
        }
