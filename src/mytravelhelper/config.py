from dataclasses import dataclass
import os


def _int_env(name: str, default: int) -> int:
    try:
        return int(os.getenv(name, str(default)))
    except ValueError:
        return default


def _float_env(name: str, default: float) -> float:
    try:
        return float(os.getenv(name, str(default)))
    except ValueError:
        return default


@dataclass(frozen=True)
class Settings:
    environment: str
    provider: str
    profile: str
    max_input_chars: int
    max_loaded_models: int
    aspect_threshold: float
    topic_threshold: float
    intent_threshold: float
    low_confidence_threshold: float
    intent_min_margin: float
    torch_threads: int


def get_settings() -> Settings:
    environment = os.getenv(
        "MYTRAVELHELPER_ENV", "development"
    ).lower()

    provider = os.getenv(
        "MYTRAVELHELPER_PROVIDER",
        "real",
    ).lower()

    return Settings(
        environment=environment,
        provider=provider,
        profile=os.getenv("MYTRAVELHELPER_PROFILE", "local").lower(),
        max_input_chars=_int_env("MYTRAVELHELPER_MAX_INPUT_CHARS", 2000),
        max_loaded_models=_int_env("MYTRAVELHELPER_MAX_LOADED_MODELS", 1),
        aspect_threshold=_float_env("MYTRAVELHELPER_ASPECT_THRESHOLD", 0.50),
        topic_threshold=_float_env("MYTRAVELHELPER_TOPIC_THRESHOLD", 0.50),
        intent_threshold=_float_env("MYTRAVELHELPER_INTENT_THRESHOLD", 0.55),
        low_confidence_threshold=_float_env(
            "MYTRAVELHELPER_LOW_CONFIDENCE_THRESHOLD", 0.60
        ),
        intent_min_margin=_float_env("MYTRAVELHELPER_INTENT_MIN_MARGIN", 0.10),
        torch_threads=_int_env("MYTRAVELHELPER_TORCH_THREADS", 1 if os.getenv("MYTRAVELHELPER_PROFILE", "local").lower() == "cloud" else min(4, os.cpu_count() or 1)),
    )
