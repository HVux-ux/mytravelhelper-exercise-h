"""Bounded, lazy CPU pipeline registry shared by Streamlit sessions."""

from __future__ import annotations

from collections import OrderedDict
from functools import lru_cache
from threading import RLock
from time import perf_counter
import gc

from mytravelhelper.config import get_settings

MODELS = {
    "sentiment": ("text-classification", "sanvo/vietnamese-sentiment-phobert"),
    "zero_shot": ("zero-shot-classification", "MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7"),
    "ner": ("token-classification", "NlpHUST/ner-vietnamese-electra-base"),
}


class ModelLoadError(RuntimeError):
    """A public model could not be loaded locally."""


class ModelRegistry:
    def __init__(self, max_loaded: int | None = None, loader=None):
        self.max_loaded = max_loaded or get_settings().max_loaded_models
        self._loader = loader
        self._models: OrderedDict[str, object] = OrderedDict()
        self._states = {key: {"state": "not_loaded", "load_duration_ms": None, "error_class": None} for key in MODELS}
        self._lock = RLock()

    def get(self, key: str):
        if key not in MODELS:
            raise KeyError(key)
        with self._lock:
            if key in self._models:
                self._models.move_to_end(key)
                return self._models[key]
            while len(self._models) >= self.max_loaded:
                old, old_model = self._models.popitem(last=False)
                self._states[old]["state"] = "not_loaded"
                del old_model
                gc.collect()
            self._states[key] = {"state": "loading", "load_duration_ms": None, "error_class": None}
            started = perf_counter()
            try:
                loader = self._loader or _load_pipeline
                model = loader(*MODELS[key])
            except Exception as exc:
                self._states[key] = {"state": "error", "load_duration_ms": round((perf_counter()-started)*1000), "error_class": type(exc).__name__}
                raise ModelLoadError(f"Could not load {key}") from exc
            self._models[key] = model
            self._states[key] = {"state": "loaded", "load_duration_ms": round((perf_counter()-started)*1000), "error_class": None}
            return model

    def states(self) -> dict:
        with self._lock:
            return {key: dict(value) for key, value in self._states.items()}


def _load_pipeline(task: str, model_id: str):
    import os
    os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
    import torch
    from transformers import pipeline

    torch.set_num_threads(get_settings().torch_threads)
    options = {"task": task, "model": model_id, "device": -1}
    if task == "token-classification":
        options["aggregation_strategy"] = "simple"
    return pipeline(**options)


@lru_cache(maxsize=1)
def get_registry() -> ModelRegistry:
    return ModelRegistry()
