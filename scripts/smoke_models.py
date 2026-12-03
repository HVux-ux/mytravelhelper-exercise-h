"""Smoke each selected public checkpoint on CPU and print real output."""

from pathlib import Path
import json
import sys
from time import perf_counter

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from mytravelhelper.models.registry import MODELS, get_registry

SAMPLES = {
    "sentiment": "Phòng sạch và nhân viên rất thân thiện.",
    "zero_shot": "Tôi cần tìm khách sạn ở Hà Nội.",
    "ner": "Tôi muốn đi Hà Nội vào ngày mai.",
}


def main(key: str) -> None:
    if key not in MODELS:
        raise SystemExit(f"Choose one of: {', '.join(MODELS)}")
    started = perf_counter()
    model = get_registry().get(key)
    load_ms = (perf_counter() - started) * 1000
    if key == "zero_shot":
        result = model(SAMPLES[key], candidate_labels=["tìm khách sạn", "đặt tour", "hỏi đường"], hypothesis_template="Yêu cầu này thuộc loại: {}.", multi_label=False)
    else:
        result = model(SAMPLES[key])
    print(json.dumps({"key": key, "model_id": MODELS[key][1], "load_ms": round(load_ms), "result": result}, ensure_ascii=False, default=str))


if __name__ == "__main__":
    main(sys.argv[1])
