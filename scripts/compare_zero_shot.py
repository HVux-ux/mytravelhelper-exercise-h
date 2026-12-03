"""Measure the smaller multilingual NLI fallback on representative Vietnamese input."""

from time import perf_counter
import json
import os

from transformers import pipeline

MODEL = os.getenv("MTH_COMPARE_MODEL", "MoritzLaurer/multilingual-MiniLMv2-L6-mnli-xnli")
LABELS = ["nơi ở", "dịch vụ", "giá cả", "đồ ăn", "di chuyển", "sạch sẽ", "địa điểm"]

started = perf_counter()
classifier = pipeline("zero-shot-classification", model=MODEL, device=-1)
load_s = perf_counter() - started
for text in ("Phòng sạch và nhân viên thân thiện", "giá hơi cao", "Bữa sáng ngon"):
    for template in ("Đoạn đánh giá này nói về {}.", "Chủ đề là {}."):
        started = perf_counter()
        result = classifier(text, candidate_labels=LABELS, hypothesis_template=template, multi_label=True)
        print(json.dumps({"text": text, "template": template, "seconds": round(perf_counter()-started, 2), "scores": list(zip(result["labels"], [round(s, 3) for s in result["scores"]]))}, ensure_ascii=False))
print(json.dumps({"model": MODEL, "load_s": round(load_s, 2)}))
