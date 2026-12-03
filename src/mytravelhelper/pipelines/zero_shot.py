"""Shared Vietnamese labels for multilingual NLI classification."""

from mytravelhelper.models.registry import get_registry

ASPECTS = {
    "accommodation": "nơi ở", "service": "dịch vụ", "price": "giá cả",
    "food": "đồ ăn", "transportation": "di chuyển", "cleanliness": "sạch sẽ",
    "location": "địa điểm",
}
INTENTS = {
    "find_a_hotel": "tìm khách sạn", "book_a_tour": "đặt tour",
    "ask_for_directions": "hỏi đường", "find_a_restaurant": "tìm nhà hàng",
    "other": "việc khác",
}

TRAVEL_CUES = {
    "accommodation": ("phòng", "khách sạn", "homestay", "chỗ ở", "nơi ở"),
    "service": ("nhân viên", "phục vụ", "dịch vụ", "lễ tân"),
    "price": ("giá", "chi phí", "đắt", "rẻ"),
    "food": ("đồ ăn", "bữa", "món", "ăn uống", "ẩm thực"),
    "transportation": ("xe", "tàu", "di chuyển", "đưa đón", "sân bay"),
    "cleanliness": ("sạch", "bẩn", "vệ sinh"),
    "location": ("vị trí", "địa điểm", "trung tâm", "gần", "xa"),
}


def shortlist_review_labels(text: str) -> dict[str, str]:
    """Reduce NLI work for explicit travel cues; fall back to all labels."""
    lowered = text.lower()
    selected = {key: display for key, display in ASPECTS.items() if any(cue in lowered for cue in TRAVEL_CUES[key])}
    return selected or ASPECTS


def rank_labels(text: str, labels: dict[str, str], template: str, multi_label: bool = True) -> list[dict]:
    raw = get_registry().get("zero_shot")(
        text, candidate_labels=list(labels.values()), hypothesis_template=template,
        multi_label=multi_label, truncation=True,
    )
    reverse = {display: key for key, display in labels.items()}
    return [
        {"label": reverse[label], "display_label": label, "score": float(score)}
        for label, score in zip(raw["labels"], raw["scores"])
    ]
