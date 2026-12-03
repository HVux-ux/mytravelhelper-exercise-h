"""Split review clauses while preserving exact offsets in the original input."""

import re

BOUNDARY = re.compile(r"[.!?;,\n]+|\b(?:nhưng mà|tuy nhiên|nhưng)\b", re.IGNORECASE)


def split_clauses(text: str) -> list[dict]:
    spans = []
    cursor = 0
    for match in BOUNDARY.finditer(text):
        start, end = cursor, match.start()
        while start < end and text[start].isspace():
            start += 1
        while end > start and text[end-1].isspace():
            end -= 1
        if start < end:
            spans.append({"text": text[start:end], "start": start, "end": end})
        cursor = match.end()
    start, end = cursor, len(text)
    while start < end and text[start].isspace():
        start += 1
    while end > start and text[end-1].isspace():
        end -= 1
    if start < end:
        spans.append({"text": text[start:end], "start": start, "end": end})
    return spans or ([{"text": text, "start": 0, "end": len(text)}] if text else [])
