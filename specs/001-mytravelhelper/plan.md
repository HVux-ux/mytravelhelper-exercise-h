# Implementation Plan: MyTravelHelper — Local Hugging Face Travel Text Intelligence

**Branch**: `001-mytravelhelper` | **Date**: 2026-11-28 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/001-mytravelhelper/spec.md`

**Technical research**: [research.md](./research.md) (Phase 0, all decisions resolved)

**Note**: Deliverable git branch is `HoangVuux-mytravelhelper` per the workspace git
rule (`<Tên người làm>-<chức năng>`). `001-mytravelhelper` is the Spec Kit feature
identifier.

## Summary

Build **MyTravelHelper**, a Vietnamese-first travel text intelligence app: a Streamlit
multipage UI over three local, free Hugging Face pipelines — Vietnamese sentiment
(`sanvo/vietnamese-sentiment-phobert`), multilingual NLI zero-shot
(`MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7`) for aspects/intent/topics,
and Vietnamese NER (`NlpHUST/ner-vietnamese-electra-base`) — plus a deterministic
temporal/slot parser. The three graded NLU flows are review sentiment with aspect
evidence (advanced task 1), travel-request intent + entities + slots (advanced task 2),
and multi-label review topics (advanced task 3). The submission additionally requires:
an executed Exercise H notebook, Python modules, `requirements.txt`, a separate
Exercise A research PDF, and a free Streamlit Community Cloud deployment (advanced
task 4) whose live URL is recorded in the notebook.

The implementation approach is a one-way layered design: **UI → typed service → lazy
model registry → local pipelines → typed JSON results → UI**. Pure logic (temporal
parsing, clause splitting, aggregation, label mapping, schemas) is model-free and
unit-tested; models are loaded lazily behind a bounded LRU registry; the same result
contracts back a labelled fixture provider so the UI is built and tested first, then
swapped to the real provider in Phase 4. Notebook, PDF, deployment, and repository
hygiene are first-class deliverables in the plan, not afterthoughts.

## Technical Context

**Language/Version**: Python 3.13.7 (verified local interpreter); Python 3.12 selected
in Streamlit Community Cloud *Advanced settings* at deploy time (current documented
mechanism; `runtime.txt` is not relied on — see research D1/D16).

**Primary Dependencies**: `torch==2.6.0` (CPU wheel via PyTorch CPU index),
`transformers==5.24.1`, `huggingface_hub==1.33.0`, `tokenizers==0.23.1`,
`sentencepiece==0.2.3`, `streamlit==1.67.0`, `numpy==2.4.6`, `pandas==3.1.1`.
Dev: `pytest==8.4.2`, `pytest-cov==7.1.0`, `nbconvert`, `jupyterlab`,
`markdown-it-py` (already present) for report rendering.

**Storage**: No database. Files only: Hugging Face model cache outside the repo
(default `~/.cache/huggingface`), notebook outputs, screenshots, and static fixtures
in `tests/fixtures/`. User input is not persisted by default.

**Testing**: `pytest 8.4.2` (unit), `streamlit.testing.v1.AppTest` (UI states,
verified importable), opt-in `RUN_MODEL_TESTS=1` integration smoke tests, and the
executed notebook as recorded end-to-end evidence. A small hand-labelled Vietnamese
evaluation set (30–50 samples) reported honestly.

**Target Platform**: Windows 11 developer machine (16 CPU cores, 16 GB-class RAM,
CUDA available but unused for the core path); Linux container on Streamlit Community
Cloud free tier for the public demo.

**Project Type**: Single Python project — Streamlit web application + research and
notebook deliverables (no backend service, no database, no mobile client).

**Performance Goals**: Warm end-to-end review analysis ≤ 15 s and request analysis
≤ 20 s on the reference laptop CPU; per-model smoke timings recorded cold vs warm;
peak resident memory measured per screen. Free cloud tier target: fit within the
approximate ~2.7 GB RAM with the residency cap, or demonstrate the documented
degraded mode. Cold model download (~1.6 GB) is reported separately, never as
inference latency.

**Constraints**: CPU-only core inference (no GPU requirement); no paid hosted
inference, credits, or paid Spaces on the critical path; no access token required for
public search/download; one resident pipeline by default (configurable);
max input 2000 characters with truncation warning; no model weights/caches/secrets in
the repository or submission; Vietnamese-first with clearly labelled English
best-effort behavior.

**Scale/Scope**: Single-user/classroom demo; 6 screens; 3 NLP feature groups;
~20 source modules; ~10 test modules; 1 notebook; 1 PDF report; 1 live deployment.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Against `.specify/memory/constitution.md` v1.0.0:

| Principle | Gate | Status / evidence |
|---|---|---|
| I. Assignment-first traceability | Every graded requirement maps to an artifact/test | **PASS** — traceability matrix below covers all Exercise A and H bullets, including 4 advanced tasks |
| II. Local-first, paid-free | No paid inference on critical path; free models only | **PASS** — three public checkpoints; paid services appear only in report/notebook as research; no token needed |
| III. Typed contracts | UI consumes JSON-serializable contracts only | **PASS** — `contracts/` defines schemas; data model defines dataclasses; fixture provider reuses contracts |
| IV. Honest uncertainty | Thresholds, MIXED, missing/clarification states, no invented facts | **PASS** — status enums, warnings, evidence offsets, acceptance thresholds in FR-003/004/005/007/008 |
| V. Reproducible evidence | Pinned deps, executed notebook, recorded smoke tests | **PASS (gated)** — pins in D2; notebook execution plan D14; Phase 2/4 gates require real outputs |
| VI. CPU-first, resource-constrained | CPU core path, lazy load, residency cap, measured memory | **PASS** — D10 registry cap; profiling is a Phase 5 gate |
| VII. Hygiene & secrets | No caches/weights/secrets committed; no token | **PASS** — `.gitignore` scope, config with no secrets, checklist scan in Phase 5 |

**Pre-design verdict: PASS.** No unjustified complexity. **Post-Phase-1 verdict: PASS**
— design artifacts (data model, contracts, quickstart) instantiate the same
constraints; no new violations introduced. The two non-trivial designs (bounded LRU
registry, fixture provider) are justified in Complexity Tracking.

## Project Structure

### Documentation (this feature)

```text
specs/001-mytravelhelper/
├── plan.md              # This file
├── research.md          # Phase 0 decisions (D1–D19)
├── data-model.md        # Phase 1 entities, schemas, state machines
├── contracts/           # Phase 1 contracts
│   ├── results.schema.json      # JSON Schema for all analysis results
│   ├── model-registry.schema.json # JSON Schema for model metadata/config
│   └── ui-states.md             # UI state machine + rendering contract
├── quickstart.md        # Phase 1 validation guide (run/verify end to end)
└── tasks.md             # Phase 2 (/speckit-tasks — NOT created here)
```

### Source Code (repository root)

```text
streamlit_app.py                     # Streamlit entrypoint: st.navigation, shared header
app_pages/
├── overview.py                      # hero, feature cards, samples, model readiness
├── review_intelligence.py           # US1: sentiment + aspects
├── request_understanding.py         # US2: intent + entities + slots
├── topic_explorer.py                # US3: multi-label topics
├── model_lab.py                     # US5: HfApi list_models + runtime states
└── methodology.py                   # limits, privacy, local-vs-hosted, sources

src/mytravelhelper/
├── config.py                        # settings/thresholds/profiles (env-driven)
├── schemas/
│   ├── enums.py                     # SentimentLabel, IntentLabel, AspectId, ...
│   └── results.py                   # dataclasses + to_dict() JSON-serializable
├── models/
│   ├── registry.py                  # bounded LRU model registry + runtime state
│   ├── loader.py                    # lazy pipeline construction, device/threads
│   └── hub_search.py               # HfApi.list_models wrapper (4 filters)
├── preprocessing/
│   ├── text_normalization.py        # whitespace/unicode/limits
│   ├── clause_splitter.py           # sentence/contrast clause segmentation + offsets
│   └── temporal_parser.py           # deterministic dates/durations/party/budget
├── pipelines/
│   ├── sentiment.py                 # text-classification + label mapping
│   ├── aspects.py                   # per-clause zero-shot aspect routing + evidence
│   ├── intent.py                    # zero-shot intent + acceptance rule
│   ├── ner.py                       # token-classification span aggregation
│   └── topics.py                    # multi-label zero-shot topics
├── services/
│   ├── analysis_service.py          # orchestrates feature flows (real provider)
│   ├── result_aggregation.py        # MIXED rule, slot merge, warnings
│   └── fixture_provider.py          # labelled "Preview data" provider (dev/UI tests)
└── ui/
    ├── components.py                # result cards, evidence tables, state banner
    ├── state.py                     # session_state helpers, keys
    ├── theme.py                     # config.toml mapping, small CSS
    └── errors.py                    # error→state mapping, safe messages

tests/
├── unit/                            # parser, splitter, aggregation, schemas, config
├── integration/                     # RUN_MODEL_TESTS=1 pipeline smokes
├── ui/                              # AppTest: 8 states, navigation, session state
└── fixtures/                        # sample reviews/requests + eval set (30–50)

notebooks/
└── MyTravelHelper_Exercise_H.ipynb  # executed evidence notebook

scripts/
├── evaluate.py                      # small hand-labelled eval metrics
├── smoke_models.py                  # individual CPU checkpoint checks
└── run_notebook.sh                  # nbconvert execute command

docs/
├── Exercise.txt                                  # assignment source (read-only)
├── exercise_a_technical_research_report.md       # report source
├── Exercise_A_Report.pdf                         # generated deliverable
├── agent-specs/                                  # supporting specs (optional)
└── screenshots/                                  # app evidence for notebook/PDF

.streamlit/config.toml               # theme + server settings
.gitignore                           # caches, weights, venv, secrets, checkpoints
requirements.txt                     # pinned runtime deps (cloud)
requirements-dev.txt                 # pytest, nbconvert, jupyterlab
README.md                            # setup, run, deploy, limitations
```

**Structure Decision**: Single project. The UI, model runtime, and pure
logic are separated by directory and by typed contracts; there is no backend or
database because the assignment needs neither and the constitution forbids
unnecessary infrastructure. `src/mytravelhelper` is a plain package (no build
backend needed; the app runs from the repo root, with `sys.path` handled by a small
path shim in `streamlit_app.py` or an editable install documented in quickstart).

## Phase 0 — Research Summary

All decisions are recorded in [research.md](./research.md) with rationale and
alternatives; no unresolved clarification items remain. Key decisions:

- **D1/D2**: local Python 3.13.7, cloud Python chosen in Advanced settings (3.12);
  pinned stack verified mutually compatible (`transformers 5.24.1` needs
  `torch>=2.6`, `hub>=1.31,<3` — both satisfied locally).
- **D3**: three verified checkpoints (MIT sentiment, MIT NLI, licence-unverified NER),
  1.63 GB total, label mappings and max sequence lengths captured from their configs.
- **D4–D8**: runtime label mapping, clause-first aspect sentiment with MIXED
  aggregation, Vietnamese NLI templates and thresholds, NER span aggregation, and a
  deterministic stdlib temporal parser (no dateparser/underthesea).
- **D10–D12**: bounded LRU model registry, programmatic multipage Streamlit, verified
  `HfApi.list_models` signature.
- **D13–D17**: pytest + AppTest + opt-in model tests; nbconvert notebook execution;
  Edge-headless PDF pipeline; Streamlit Community Cloud deployment mechanics; git
  branching per user rules.
- **D19**: risk table with explicit validation gates (notably transformers 5.x model
  compatibility as a Phase 2 hard gate and cloud memory as a Phase 5 gate).

## Phase 1 — Design Summary

- **Data model** ([data-model.md](./data-model.md)): nine result entities plus config
  and runtime-state entities, with field types, invariants, enums, and the
  request/clarification state machine.
- **Contracts** ([contracts/](./contracts/)): JSON Schema for analysis results and
  model registry entries; UI state machine contract shared by real and fixture
  providers.
- **Quickstart** ([quickstart.md](./quickstart.md)): install, run, test, notebook
  execution, PDF build, and deployment validation scenarios with expected outcomes.

## Requirement Traceability

Maps every graded requirement to spec FRs and the artifact that will prove it.
Status is *planned* until the named gate passes.

| # | Assignment requirement (A = Exercise A, H = Exercise H) | Spec FR | Evidence artifact / gate |
|---|---|---|---|
| 1 | A: HF overview, services, free vs paid | FR-017 | Exercise A PDF §1; citation check gate |
| 2 | A: text-classification, zero-shot, token-classification details (purpose/I-O/models/limits) | FR-017, FR-003/005/008 | PDF §2; notebook model table + smoke tests |
| 3 | A: `HfApi.list_models` with `search`, `pipeline_tag`, `sort`, `limit` | FR-010 | PDF §3; notebook search cells; Model Lab screen |
| 4 | A: local `transformers.pipeline` install/cache/resources/limitations | FR-013, FR-015, FR-017 | PDF §4; notebook setup cell; Methodology screen |
| 5 | A: paid services — plans/credits, Inference Providers, `InferenceClient` vs HTTP, errors, local comparison, Spaces vs Streamlit Cloud | FR-017 | PDF §5 with dated citations; no implementation dependency |
| 6 | A: proposed processing flow per feature (Task, model, input/output) | FR-003/004/005/006/007/008 | PDF §6.3–6.5; data-model + contracts |
| 7 | H: objectives + requirements analysis | FR-016 | Notebook §1–2 |
| 8 | H: architecture (pipeline diagram) | FR-016 | Notebook §3 (Mermaid rendered); Methodology page |
| 9 | H: environment setup (transformers, CPU torch, streamlit, model download) | FR-015, NFR-001 | Notebook §4; quickstart clean-install gate |
| 10 | H: model intro (name/task/languages/size/reason) + Hub discovery | FR-010, FR-016, NFR-006 | Notebook §5–6; Model Lab cards |
| 11 | H: per-model environment smoke tests | FR-016, FR-019 | Notebook §8; Phase 2 gate |
| 12 | H: app run + basic/extended tests | FR-001/002/012/016 | Notebook §12–13; AppTest gate |
| 13 | H advanced 1: sentiment + aspect-based (price, service, room, food) | FR-003, FR-004 | US1; notebook §9; SC-001 |
| 14 | H advanced 2: intent classification + entity extraction | FR-005, FR-006, FR-007 | US2; notebook §10; SC-001 |
| 15 | H advanced 3: topic detection in reviews | FR-008 | US3; notebook §11; SC-001 |
| 16 | H advanced 4: deploy to Streamlit Community Cloud + URL | FR-018 | US4; notebook §14; SC-006 |
| 17 | Submission: notebook + `.py` files/modules + `requirements.txt`; no model cache | FR-014, FR-015, FR-016 | Submission scan gate; SC-009 |
| 18 | Free services only, no credits/upgrades | FR-013 | Dependency + network audit; Constitution II |
| 19 | Vietnamese-first support; multilingual model guidance | FR-022 | Language warnings; notebook §6 notes |
| 20 | Streamlit Cloud memory constraint (~2.7 GB) | NFR-003 | Residency cap + Phase 5 memory profile |
| 21 | Exercise A PDF is separate from the notebook | FR-017 | Two distinct deliverables in checklist |

Cross-cutting functional requirements not tied to a single assignment bullet are
delivered as follows, and are verified by their named artifacts:

| FR | Delivery artifact |
|---|---|
| FR-002 (submit-only inference) | `app_pages/*` forms; AppTest tests assert no rerun inference |
| FR-009 (typed results, no raw models) | `src/mytravelhelper/schemas/results.py` + `contracts/results.schema.json`; schema round-trip tests |
| FR-011 (lazy load + residency cap) | `src/mytravelhelper/models/registry.py`; runtime-state tests; Phase 2 gate |
| FR-012 (eight UI states) | `contracts/ui-states.md`; `tests/ui/` AppTest coverage |
| FR-020 (failure-to-state mapping) | `src/mytravelhelper/ui/errors.py`; fake-loader tests; quickstart §3/§9 |
| FR-021 (input validation/limits) | `preprocessing/text_normalization.py`; unit + AppTest invalid-input tests |
| FR-023 (configurable thresholds) | `config.py` + `contracts/model-registry.schema.json`; threshold tests |
| FR-024 (secret-free logging) | `ui/errors.py` + logging helpers; Phase 5 secret scan |
| FR-025 (methodology transparency) | `app_pages/methodology.py`; notebook §15 and PDF cross-check |

## Implementation Phases and Acceptance Gates

Aligned with `docs/mytravelhelper_spec_pack/MASTER_PLAN.md` §8 and Constitution
Development Workflow. `tasks.md` will expand these into ordered tasks.

### Phase 0 — Requirements + Spec Kit foundation (this plan)

- Constitution ratified; spec, plan, research, data model, contracts, quickstart
  generated; traceability matrix approved.
- **Gate**: no unresolved P0 requirement, no competing model/result contracts, no
  unclear UI states. ✔ satisfied by this plan.

### Phase 1 — UI shell with fixture provider

- Build entrypoint, theme, six pages, shared components, forms, session state, all
  eight states, and the labelled fixture provider.
- **Gate**: every assignment feature is demonstrable through the UI using clearly
  labelled `Preview data`; switching provider requires no page-layout change; AppTest
  covers all eight states.

### Phase 2 — Model registry and local runtime

- Implement config, registry/LRU eviction, lazy loader, runtime states, Hub search,
  `.gitignore`, pinned requirements; install `sentencepiece` + `transformers`.
- **Gate (hard)**: each of the three checkpoints loads on CPU and returns the
  expected schema for a sample; label mappings verified from configs; timings and
  memory recorded; `transformers 5.24.1` compatibility confirmed (fallback decision
  if not).

### Phase 3 — NLP pipelines

- Implement normalization/clause splitting, sentiment + aspect aggregation,
  intent + NER + temporal parser, topics, warnings and confidence rules.
- **Gate**: unit tests pass; canonical Vietnamese examples produce expected
  structures; MIXED, low-confidence, missing-slot, and clarification paths work;
  evidence offsets always point into the original input.

### Phase 4 — Integration, tests, notebook

- Swap fixture provider for the real analysis service; run pytest (unit/UI/opt-in
  integration); build the hand-labelled eval set and honest metrics; author and
  execute the notebook with screenshots, timings, and the three feature
  demonstrations.
- **Gate**: all three feature groups work from form submit through rendering; the
  notebook has executed outputs for every required section; limitations are recorded.

### Phase 5 — Deployment + final submission

- Pin dependencies, verify clean install, initialize git and branch, publish to
  GitHub (user-authenticated), deploy to Streamlit Community Cloud with Python 3.12
  in Advanced settings, record the live URL in the notebook, copy and check the
  supplied Exercise A PDF, run the submission scan.
- **Gate**: live app works after cold start; URL + date in notebook; no weights,
  caches, secrets, or tokens in the repo; PDF text-extractable with all required
  topics; checklist §11 of the master plan fully checked.

## Complexity Tracking

> Only complexity beyond the minimum is listed; everything else follows the
> single-project structure.

| Complexity | Why Needed | Simpler Alternative Rejected Because |
|---|---|---|
| Bounded LRU `ModelRegistry` (instead of plain `@st.cache_resource` per model) | Three base models ≈1.6 GB can exceed the free cloud RAM budget; residency must be deterministic and observable | Plain cache_resource has unbounded residency and unspecified eviction, so the cloud memory gate could not be met or measured |
| Fixture provider behind the same contracts | UI-first development and eight-state AppTest coverage before models download; also prevents presenting mocks as real inference | Building UI after models forces slow test cycles; direct mock dictionaries inside pages would drift from contracts and risk unlabelled mock output |
| Deterministic temporal parser (in-house) | Assignment requires date/time slots that the NER model cannot provide; needs to be offline, auditable, testable | `dateparser` adds dependency/version risk and locale-magic; using the NER model for dates would fabricate slots (Constitution IV) |
| Cloud profile / residency configuration | Free tier limits differ from the 16 GB laptop | Removing models degrades graded features; hardcoding would break one of the two environments |
| Exercise A PDF copy check | The user supplied the report PDF and requested a copy-only workflow | Re-rendering could alter the submitted document |

## Risks and Open Gates

See research D19 for likelihood/mitigation. The two release-blocking unknowns are:
1. **Model compatibility with `transformers 5.24.1`** — resolved by the Phase 2 smoke
   gate; fallback checkpoints documented in D3.
2. **Cloud memory/cold start** — resolved by the Phase 5 profile gate and the
   documented degraded mode (one resident model at a time).

User-authenticated steps (must be requested, not assumed): creating the GitHub
repository, pushing, and authorizing Streamlit Community Cloud to deploy it. The plan
prepares all artifacts and exact steps; the live URL is recorded after the user
completes those actions.
