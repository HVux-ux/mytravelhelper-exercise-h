from enum import StrEnum


class AnalysisState(StrEnum):
    IDLE = "idle"
    INVALID_INPUT = "invalid_input"
    LOADING = "loading"
    SUCCESS = "success"
    LOW_CONFIDENCE = "low_confidence"
    PARTIAL_RESULT = "partial_result"
    MODEL_UNAVAILABLE = "model_unavailable"
    INFERENCE_ERROR = "inference_error"
