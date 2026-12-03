"""Public model discovery required by Exercise A and H."""

from __future__ import annotations


def search_models(search: str = "", pipeline_tag: str = "text-classification", sort: str = "downloads", limit: int = 10) -> list[dict]:
    from huggingface_hub import HfApi

    if not 1 <= limit <= 25:
        raise ValueError("limit must be from 1 to 25")
    models = HfApi().list_models(
        search=search.strip() or None,
        pipeline_tag=pipeline_tag,
        sort=sort,
        limit=limit,
        full=True,
    )
    return [{
        "model_id": model.id,
        "pipeline_tag": model.pipeline_tag,
        "downloads": model.downloads or 0,
        "likes": model.likes or 0,
        "tags": model.tags or [],
    } for model in models]
