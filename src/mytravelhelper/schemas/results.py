from typing import Any, TypedDict


class AnalysisResult(TypedDict, total=False):
    state: str
    fixture_data: bool
    model_ids: list[str]
    elapsed_ms: float
    warnings: list[dict[str, Any]]
