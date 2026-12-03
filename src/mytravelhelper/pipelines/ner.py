"""Aggregate named entities and keep original character offsets."""

from mytravelhelper.models.registry import get_registry

TYPE_MAP = {"LOC": "LOCATION", "LOCATION": "LOCATION", "PER": "PERSON", "PERSON": "PERSON", "ORG": "ORGANIZATION", "ORGANIZATION": "ORGANIZATION", "MISC": "MISC"}


def extract_entities(text: str) -> list[dict]:
    raw = get_registry().get("ner")(text[:600])
    entities = []
    for item in raw:
        start, end = int(item["start"]), int(item["end"])
        label = str(item.get("entity_group", item.get("entity", "UNKNOWN")))
        short = label.split("-")[-1].upper()
        if not 0 <= start < end <= len(text):
            continue
        entities.append({
            "text": text[start:end], "entity_type": TYPE_MAP.get(short, "UNKNOWN"),
            "raw_label": label, "score": float(item["score"]),
            "start": start, "end": end, "normalized_value": None,
            "normalization_status": "extracted",
        })
    return entities
