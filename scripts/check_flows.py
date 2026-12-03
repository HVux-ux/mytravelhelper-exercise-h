"""Exercise the three real analysis flows and validate the result schema."""

from pathlib import Path
import json
import sys

from jsonschema import validate

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from mytravelhelper.services.analysis_service import AnalysisService

SCHEMA = json.loads((ROOT / "specs/001-mytravelhelper/contracts/results.schema.json").read_text(encoding="utf-8"))
SAMPLES = {
    "review": "Phòng sạch và nhân viên thân thiện, nhưng giá hơi cao. Bữa sáng ngon.",
    "request": "Tìm giúp tôi khách sạn gần Hồ Gươm cho hai người, hai đêm từ ngày 15 tháng 12.",
    "topics": "Đồ ăn ngon, phòng hơi nhỏ, giá hợp lý và xe buýt ở xa.",
}


def main():
    service = AnalysisService()
    for name, method in (("review", service.analyze_review), ("request", service.analyze_request), ("topics", service.analyze_topics)):
        result = method(SAMPLES[name])
        validate(result, SCHEMA)
        print(json.dumps({
            "flow": name, "kind": result["kind"], "elapsed_ms": result["elapsed_ms"],
            "overall": result.get("overall_label"),
            "intent": result.get("intent", {}).get("label"),
            "aspects": len(result.get("aspects", [])), "entities": result.get("entities", []),
            "topics": [t["topic"] for t in result.get("topics", [])],
        }, ensure_ascii=False))


if __name__ == "__main__":
    main()
