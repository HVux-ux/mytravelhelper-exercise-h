"""Vietnamese review sentiment through the local text-classification pipeline."""

from mytravelhelper.models.registry import get_registry

LABELS = {"negative": "NEGATIVE", "neutral": "NEUTRAL", "positive": "POSITIVE"}


def classify_sentiment(text: str) -> tuple[str, float]:
    raw = get_registry().get("sentiment")(text, truncation=True)[0]
    key = str(raw["label"]).lower().strip()
    if key not in LABELS:
        raise ValueError(f"Unknown sentiment label: {key}")
    return LABELS[key], float(raw["score"])
