"""Small, auditable Vietnamese travel slot parser."""

from datetime import date, datetime, timedelta
import re
from zoneinfo import ZoneInfo

NUMBERS = {"một": 1, "hai": 2, "ba": 3, "bốn": 4, "năm": 5, "sáu": 6, "bảy": 7, "tám": 8, "chín": 9, "mười": 10}


def _slot(raw=None, value=None, status="missing", source="none", confidence=None):
    return {"raw_phrase": raw, "normalized_value": value, "status": status, "source": source, "confidence": confidence}


def parse_slots(text: str, today: date | None = None) -> dict:
    today = today or datetime.now(ZoneInfo("Asia/Ho_Chi_Minh")).date()
    slots = {key: _slot() for key in ("location", "start_date", "duration_nights", "party_size", "budget")}
    lowered = text.lower()
    relative = re.search(r"\b(hôm nay|ngày mai|ngày kia|tuần sau)\b", lowered)
    absolute = re.search(r"\b(?:ngày\s+)?(\d{1,2})[/-](\d{1,2})(?:[/-](\d{4}))?\b|\bngày\s+(\d{1,2})\s+tháng\s+(\d{1,2})(?:\s+năm\s+(\d{4}))?", lowered)
    if relative:
        phrase = relative.group(0)
        if phrase == "tuần sau":
            slots["start_date"] = _slot(phrase, None, "needs_clarification", "parser", None)
        else:
            offset = {"hôm nay": 0, "ngày mai": 1, "ngày kia": 2}[phrase]
            slots["start_date"] = _slot(phrase, (today + timedelta(days=offset)).isoformat(), "normalized", "parser", 1.0)
    elif absolute:
        day = int(absolute.group(1) or absolute.group(4))
        month = int(absolute.group(2) or absolute.group(5))
        year_text = absolute.group(3) or absolute.group(6)
        raw = absolute.group(0)
        if year_text is None:
            slots["start_date"] = _slot(raw, None, "needs_clarification", "parser", None)
        else:
            try:
                slots["start_date"] = _slot(raw, date(int(year_text), month, day).isoformat(), "normalized", "parser", 1.0)
            except ValueError:
                slots["start_date"] = _slot(raw, None, "needs_clarification", "parser", None)
    duration = re.search(r"\b(\d+|một|hai|ba|bốn|năm|sáu|bảy|tám|chín|mười)\s*(đêm|ngày)\b", lowered)
    if duration:
        n = int(duration.group(1)) if duration.group(1).isdigit() else NUMBERS[duration.group(1)]
        slots["duration_nights"] = _slot(duration.group(0), n, "normalized", "parser", 1.0)
    party = re.search(r"\b(\d+|một|hai|ba|bốn|năm|sáu|bảy|tám|chín|mười)\s+người\b", lowered)
    if party:
        n = int(party.group(1)) if party.group(1).isdigit() else NUMBERS[party.group(1)]
        slots["party_size"] = _slot(party.group(0), n, "normalized", "parser", 1.0)
    budget = re.search(r"\b(?:dưới\s+)?(\d+(?:[.,]\d+)?)\s*triệu\b", lowered)
    if budget:
        value = int(float(budget.group(1).replace(",", ".")) * 1_000_000)
        slots["budget"] = _slot(budget.group(0), value, "normalized", "parser", 1.0)
    return slots
