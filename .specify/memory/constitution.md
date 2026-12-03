# MyTravelHelper Constitution

<!--
  Ratified from the approved planning pack (docs/mytravelhelper_spec_pack/MASTER_PLAN.md §9)
  on 2026-11-28. This constitution governs the MyTravelHelper feature
  (specs/001-mytravelhelper) for both the Exercise H application and the
  Exercise A research deliverable.
-->

## Core Principles

### I. Assignment-First Traceability (NON-NEGOTIABLE)

Every graded requirement in the assignment brief MUST map to an implementation
artifact, a test, a notebook output, or a submitted document. No feature may be
declared complete on the strength of a plan, a mock screen, or an unexecuted
notebook cell. The grader's view is the acceptance view: if it is not visible in
the notebook, the report, the running app, or the live deployment, it does not
count.

### II. Local-First and Paid-Free Core

The working application MUST run free public Hugging Face models locally through
`transformers.pipeline` on CPU. The core demo MUST NOT depend on Inference
Providers, paid credits, paid compute, or a paid Space. Paid services are a
research and comparison topic only (Exercise A); they may appear as documented
future work but never on the critical inference path. Downloading public model
weights on first use is the only allowed network dependency at runtime.

### III. Typed Contracts Between UI and NLP

The Streamlit presentation layer MUST consume only JSON-serializable result
objects produced by the NLP/service layer. No raw `transformers` pipelines,
tensors, or tokenizer objects may leak into UI code. The same result contract
MUST be used by the real pipeline provider and by any fixture/preview provider so
that the UI can be developed and tested before models are wired in, and so a
labelled fixture can never be mistaken for real inference.

### IV. Honest Uncertainty over Fabricated Certainty

The application MUST NOT invent entities, dates, venues, or polarities. Model
scores are model scores, not calibrated probabilities. Whenever a prediction is
below its configured threshold, ambiguous, unsupported by the input language, or
missing evidence, the result MUST be marked uncertain/needs clarification and the
raw input span MUST be preserved. A location span is a candidate place mention,
never a verified hotel or destination.

### V. Reproducible Evidence

Every model claim MUST be backed by an executed smoke test with recorded model
ID, revision, library versions, device, cold/warm timing, and observed output.
Dependencies MUST be pinned in `requirements.txt`; a clean environment MUST be
able to install, download models, and run the app and tests. Notebooks are
submitted with saved outputs; a notebook of unexecuted code is not evidence.
A hand-labelled evaluation set is preferred over attractive demo examples, and
its size and limitations MUST be stated honestly.

### VI. CPU-First, Resource-Constrained by Design

CPU is the reference execution target, even when a local GPU is available.
Model selection, residency, sequence length, and thread counts MUST be chosen so
the app fits an ordinary student laptop and, where possible, the ~2.7 GB RAM
budget of Streamlit Community Cloud's free tier. Lazy loading and a bounded model
residency policy are mandatory; opening the app must not eagerly load every
model.

### VII. Repository Hygiene and Secret Safety

Model caches, weights, virtual environments, notebook checkpoints, and temporary
files MUST NOT be committed or submitted. Access tokens and secrets MUST never
appear in source, notebooks, logs, screenshots, or the repository; public model
search and download MUST NOT require a token. User-facing errors MUST be safe,
while diagnostic detail stays in logs without credentials.

## Additional Constraints

**Technology stack.** Python 3.13 is the verified local interpreter; Streamlit
Community Cloud uses Python 3.12 selected in deployment Advanced settings
(re-verified at deploy time). Core runtime dependencies:
`torch` (CPU build), `transformers`, `huggingface_hub`, `streamlit`,
`sentencepiece`, `pandas`, plus `numpy`; development dependencies: `pytest`.
Versions are pinned after the Phase 0 smoke test. No database, backend service,
or external travel API is introduced; the assignment does not need one.

**Models.** The baseline stack is:
`sanvo/vietnamese-sentiment-phobert` (text classification),
`MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7` (zero-shot
classification for aspects, intent, topics), and
`NlpHUST/ner-vietnamese-electra-base` (token classification). Model choices are
provisional until the Phase 2 CPU smoke tests and the travel-text evaluation set
confirm them; the unclear NER checkpoint licence MUST remain flagged.

**Memory.** One pipeline is resident by default after the 2026-12-03 local memory
test; the limit is configurable with `MYTRAVELHELPER_MAX_LOADED_MODELS`.
Peak resident memory MUST be measured, not assumed.

**Deliverables.** The submission contains the executed notebook, Python source and
modules, `requirements.txt`, a README, and a separate Exercise A PDF. Model caches
and weights are excluded. The Streamlit Community Cloud URL is recorded in the
notebook.

## Development Workflow

Work proceeds in the five phases of `docs/mytravelhelper_spec_pack/MASTER_PLAN.md`
§8 (foundation → UI shell with fixture adapter → model registry/local runtime →
NLP pipelines → integration/tests/notebook → deployment/submission). Each phase
ends at its acceptance gate before the next begins.

1. Tests for pure logic (temporal parser, aggregation, label mapping, schema
   serialization) are written with the implementation and MUST pass before the
   phase gate.
2. Model-dependent integration tests are opt-in (`RUN_MODEL_TESTS=1`) because
   they download ~1.6 GB of weights; the notebook smoke tests remain the primary
   recorded evidence.
3. UI changes MUST be exercised through the eight-state contract
   (`idle`, `invalid_input`, `loading`, `success`, `low_confidence`,
   `partial_result`, `model_unavailable`, `inference_error`) before the gate.
4. Constitution compliance is checked at every phase gate; violations require an
   explicit, written justification in the plan's Complexity Tracking table.
5. Implementation proceeds one phase at a time; a full SDD cycle is not an excuse
   to build everything in one run.

## Governance

This constitution supersedes ad-hoc implementation preferences for this feature.
Amendments require: a written proposal, a recorded rationale, a migration note
for affected artifacts, and an update to the version line below. All design
reviews and phase gates MUST verify compliance. The `speckit-analyze` pass and
the final submission checklist are the last compliance checkpoints before
submission.

**Version**: 1.0.0 | **Ratified**: 2026-11-28 | **Last Amended**: 2026-11-28
