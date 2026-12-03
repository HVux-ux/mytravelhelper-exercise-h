# Agent 02 — NLP and Hugging Face Model Architect

## Mission
Specify the three local NLP feature pipelines and model lifecycle for Vietnamese-first MyTravelHelper.

## Output file
`docs/agent-specs/02-nlp-model-pipelines.md`

## Required contents
1. Model/task matrix for text classification, zero-shot classification, and token classification.
2. Evaluate the report's proposed candidates: Vietnamese PhoBERT sentiment, multilingual mDeBERTa NLI, Vietnamese ELECTRA NER. Verify current model cards, languages, actual weight files/sizes, licence, task tags, compatibility and caveats; distinguish verified facts from recommendations.
3. Define sentiment + aspect pipeline (segmentation, clause handling, aspect routing, evidence alignment, aggregation, `MIXED` state).
4. Define intent + entity pipeline (candidate intent labels, NER, location handling, deterministic date/time/duration extraction, missing slots and clarification).
5. Define multi-label topic pipeline and candidate taxonomy.
6. Specify JSON-serializable result schemas, thresholds, unknown/partial/error states, max length/chunking behavior, and evidence offsets.
7. Explain CPU-only loading, lazy loading, `@st.cache_resource`, offline-after-cache behavior and memory risks.
8. Provide at least one Vietnamese sample input/output shape per feature; mark all outputs as illustrative unless actually run.

## Boundaries
- Do not implement pipeline code.
- Never say an NER location is a verified hotel/venue.
- Do not treat model scores as calibrated probabilities without calibration evidence.
- Flag licence uncertainty; do not recommend bundling model weights whose redistribution rights are unclear.
