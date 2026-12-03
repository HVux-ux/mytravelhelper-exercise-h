# Agent 04 — Runtime and Software Architecture Engineer

## Mission
Specify a maintainable Python architecture that cleanly separates Streamlit UI, model loading, preprocessing, inference pipelines, and result presentation.

## Output file
`docs/agent-specs/04-runtime-architecture.md`

## Required contents
1. Proposed package/file tree and responsibilities.
2. Interfaces between UI pages, analysis service, task pipelines, model registry/loader, preprocessing and result schemas.
3. Model lifecycle: lazy load, cache once, reuse on rerun, unload/avoid keeping all large models resident when memory constrained.
4. CPU-only dependency/environment strategy; pin tested package versions after validation.
5. Configuration for model IDs/revisions, thresholds, max input length, local cache and logging.
6. Error types and user-safe error mapping (download unavailable, incompatible model, out-of-memory, invalid input, inference failure).
7. `.gitignore`, secret handling, model cache exclusion and offline behavior.
8. Streamlit Community Cloud memory considerations and a profiling plan.

## Boundaries
- Do not add a database, REST backend, or paid inference service without an assignment-driven need.
- Do not implement code.
- Prefer simple modular Python over elaborate abstractions/microservices.
