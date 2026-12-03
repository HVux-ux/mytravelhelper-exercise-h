# Phase 0 Research — MyTravelHelper

**Feature**: `001-mytravelhelper` | **Date**: 2026-11-28 | **Plan**: `plan.md`

All unknowns from the Technical Context and the planning pack are resolved below.
Every external fact marked **verified** was checked on 2026-11-28 from this
workspace; facts from the approved research report are marked **report**; anything
else is **assumption** and has a validation gate.

## Verified environment probes (2026-11-28)

| Probe | Result |
|---|---|
| Local interpreter | Python 3.13.7 (`py`), pip 26.3 |
| Installed packages | `torch 2.6.0+cu124` (CUDA available, 16 CPU cores), `streamlit 1.67.0`, `huggingface_hub 2.4.0`, `numpy 2.4.6`, `pandas 3.1.1`, `pytest 8.4.2`, `altair 6.3.0`, `ipykernel 7.4.0`, `nbformat 5.11.1`, `markdown-it-py 4.2.0`, `pydantic 2.13.4` |
| Missing locally | `transformers`, `sentencepiece`, `nbconvert`, `jupyterlab`, `pandoc` |
| Network | `https://huggingface.co/api/models` reachable (HTTP 200); PyPI reachable |
| Git | installed (2.56.0); workspace is **not** a git repository yet |
| PDF tooling | Microsoft Edge present at `C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe`; no pandoc, no wkhtmltopdf; Node 25 + npx available |
| Streamlit test harness | `streamlit.testing.v1.AppTest` imports successfully |

## D1 — Language and runtime versions

**Decision**: Primary development on the verified local **Python 3.13.7**; the
Streamlit Community Cloud deployment selects **Python 3.12** (or the closest
supported version) in the deploy dialog's Advanced settings.

**Rationale**: The host interpreter is 3.13.7 and every planned dependency
supports it (`transformers` requires >=3.11, `torch 2.6` ships cp313 wheels,
`sentencepiece 0.2.3` requires >=3.10). Current Streamlit docs state Community
Cloud supports all Python versions still receiving security updates, **defaults to
3.12**, and the version is chosen in the "Python version" dropdown under Advanced
settings — *not* via `runtime.txt` (recent reports show `runtime.txt` being
ignored, e.g. [streamlit#15326](https://github.com/streamlit/streamlit/issues/15326),
and the current deploy docs make no `runtime.txt` promise:
[docs](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)).
3.12 maximizes binary-wheel availability for `torch` and `sentencepiece` on the
cloud image.

**Alternatives considered**: 3.13 on Cloud (supported, but less wheel coverage on
the cloud OS image); pinning `runtime.txt` (unreliable per current docs); 3.11
(needlessly old, loses host parity).

**Validation gate**: Phase 5 records the actual cloud Python version from build
logs and the app's `sys.version` in the notebook.

## D2 — Dependency pins

**Decision** (`requirements.txt`, exact pins confirmed installable together):

```text
--extra-index-url https://download.pytorch.org/whl/cpu
torch==2.6.0            # resolves to 2.6.0+cpu from the CPU index on Linux/Windows
transformers==5.24.1
huggingface_hub==1.33.0
sentencepiece==0.2.3
tokenizers==0.23.1
streamlit==1.67.0
numpy==2.4.6
pandas==3.1.1
```

`pytest==8.4.2` and `pytest-cov==7.1.0` move to `requirements-dev.txt` (not needed
by the cloud app). `nbconvert` + `jupyterlab` are added to `requirements-dev.txt`
for notebook execution.

**Rationale**: `transformers 5.24.1` (PyPI, verified) requires `torch>=2.6` and
`huggingface-hub>=1.31,<3.0` — exactly matching the installed torch 2.6.0 and hub
1.33.0, so local and cloud environments agree. `tokenizers 0.23.1` also requires
`huggingface-hub<2.0`, which is why the initial 2.4.0 pin was corrected after
`pip check`. `sentencepiece` is required by the mDeBERTa-v3 tokenizer; the
PyPI wheel is pure-dependency and light. The `--extra-index-url` lets pip/uv
prefer the CPU `+cpu` local version over the huge CUDA wheel on Linux, keeping
the cloud install smaller; if the resolver still selects the CUDA wheel, Phase 5
pins `torch==2.6.0+cpu` explicitly.

**Alternatives considered**: `transformers 4.57.6` (last 4.x) — rejected because it
pins `huggingface-hub<1.0` while the verified hub is 2.4.0 and the modern
`list_models`/pipeline APIs used here are validated on 5.x; downgrading would
cascade. Unpinned dependencies — rejected by the constitution (reproducibility).
Latest `transformers 5.24.1` chosen over newest torch (2.15) because the local
CUDA torch 2.6.0 is already installed and matches `torch>=2.6`.

**Risk/validation gate**: `transformers 5.x` must still load the three chosen
checkpoints (PhoBERT/DeBERTa-v2/ELECTRA). Phase 2 smoke test is a hard gate; if a
checkpoint fails, the fallback is a documented alternative checkpoint (D3
alternatives), not an unpinned downgrade.

## D3 — Model selection (verified Hub metadata)

**Decision**: keep the research report's Vietnamese-first stack.

| Role | Model ID | Task | Verified facts (2026-11-28) |
|---|---|---|---|
| Sentiment | `sanvo/vietnamese-sentiment-phobert` | text-classification | `RobertaForSequenceClassification`; `id2label` = 0 negative, 1 neutral, 2 positive; `max_position_embeddings` 258 → **effective 256 tokens**; weights `model.safetensors` 540 MB; licence MIT; tokenizer files `vocab.txt` + `bpe.codes` (slow `PhobertTokenizer`, **no `tokenizer.json`**) |
| Zero-shot (aspects, intent, topics) | `MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7` | zero-shot-classification | `DebertaV2ForSequenceClassification`; `id2label` = entailment/neutral/contradiction; `max_position_embeddings` 512; safetensors 557.7 MB (+ duplicate pytorch bin); licence MIT; `spm.model` + `tokenizer.json` (needs `sentencepiece`) |
| NER | `NlpHUST/ner-vietnamese-electra-base` | token-classification | `ElectraForTokenClassification`; `id2label` = B/I-LOCATION, B/I-MISCELLANEOUS, B/I-ORGANIZATION, B/I-PERSON, O; max 512; safetensors 532.3 MB; **licence field absent — status unverified** |

Total downloaded weights ≈ **1.63 GB** (use `safetensors`; transformers ignores the
redundant `.bin` when safetensors exists, halving that if both are fetched).

**PhoBERT tokenizer risk resolved**: the historical PhoBERT tokenizer depended on
the unmaintained C++ `fastBPE` package (no cp313 wheels), but the current
`transformers` `tokenization_phobert.py` on `main` imports only
`PreTrainedTokenizer` and reads `bpe.codes` through pure Python — **no `fastBPE`
import exists** (verified from the upstream source). This is why the model remains
viable; the smoke test must still confirm `AutoTokenizer.from_pretrained` picks the
slow tokenizer and yields sane token counts.

**Alternatives considered**: `wonrax/phobert-base-vietnamese-sentiment` (higher
downloads, licence absent) — rejected as primary because the approved report
already evaluates `sanvo/…` (MIT); keep as fallback if sanvo fails. English
`distilbert-base-uncased-finetuned-sst-2-english` — rejected: English-only, and
the feature is Vietnamese-first. `Davlan/xlm-roberta-base-ner-hrl` — rejected:
~1.1 GB and weaker Vietnamese location precision than a Vietnamese-specific NER
checkpoint; keep as fallback. A generative LLM — rejected by Constitution VI
(CPU/memory) and II (no paid inference).

**Licence**: the NER checkpoint's missing licence is carried into report, notebook,
UI metadata, and the final checklist (Constitution NFR-006). Redistribution of
weights is not part of the submission (cache excluded), so the immediate risk is
attribution/use, not repository contamination.

## D4 — Sentiment label mapping

**Decision**: map labels at runtime from `config.id2label` (case-insensitive) into
`POSITIVE | NEGATIVE | NEUTRAL`; if any expected label is missing or unknown, raise
a configuration error and surface `model_unavailable` — never guess a mapping.

**Rationale**: the verified config yields exactly `negative`, `neutral`,
`positive`, but a future revision could change casing/order. Guessing would
violate Constitution IV.

## D5 — Aspect-based sentiment approach

**Decision**: clause-first pipeline.

1. Normalize whitespace/punctuation; split on sentence terminators and contrast
   connectors (`nhưng`, `tuy nhiên`, `nhưng mà`, `.`, `!`, `?`, `;`) into clause
   segments with character offsets into the original input.
2. Run zero-shot multi-label classification **per clause** over aspect labels
   (`accommodation`, `service`, `price`, `food`, `transportation`, `cleanliness`,
   `location`) with hypothesis template `"Đoạn đánh giá này nói về {}."`,
   threshold default **0.50**.
3. For each (clause, aspect) pair above threshold, run sentiment on the clause text;
   attach the clause as `evidence_text` with exact start/end offsets; keep
   `threshold_used`.
4. Aggregate: if both POSITIVE and NEGATIVE aspect/segment findings pass the
   polarity confidence floor (default 0.60), overall = **MIXED**; otherwise
   confidence-weighted mean of the strongest surviving polarity. The aggregation
   and its inputs are returned so the UI can explain the result.

**Rationale**: the sentence-level Vietnamese sentiment model cannot do aspect
conditioning itself, and prepending aspect cues would feed the model an input
format it was not trained on (report §6.3). Clause routing keeps evidence exact and
makes MIXED honest.

**Alternatives considered**: one multi-class aspect-sentiment model (none suitable
and free verified); aspect-conditioned prompting of an LLM (paid/generative,
excluded); character-level sentence-level sentiment with a separate aspect model
(the same idea, but without clause boundaries → evidence drift).

**Risk**: clause splitting can break on abbreviations and unpunctuated reviews; a
fallback single-segment path is covered by tests, and ambiguity is surfaced as a
warning rather than an invented quote.

## D6 — Zero-shot templates and thresholds

**Decision**: pass natural-language Vietnamese labels to the model and map them to
canonical IDs.

| Use | Candidate labels (Vietnamese phrasing passed to model) | Template |
|---|---|---|
| Aspects | khách sạn / nơi ở, dịch vụ, giá cả, đồ ăn, di chuyển, sạch sẽ, địa điểm | `"Đoạn đánh giá này nói về {}."` |
| Intent | tìm khách sạn, đặt tour, hỏi đường, tìm nhà hàng, việc khác | `"Yêu cầu này thuộc loại: {}."` |
| Topics | đồ ăn, nơi ở, giá cả, di chuyển, dịch vụ, sạch sẽ, địa điểm | `"Đánh giá này đề cập đến {}."` |

Defaults in one config module: aspect threshold `0.50`, topic threshold `0.50`,
intent acceptance `0.55` **and** top-1 − top-2 margin `>= 0.10`, sentiment
low-confidence floor `0.60`, max input `2000` chars. All overridable by env vars
(`MYTRAVELHELPER_*`) for experiments and recorded in the result
(`threshold_used`).

**Rationale**: NLI models score grammatical phrases better than underscore IDs;
the display label is the Vietnamese phrase while the stable ID is canonical
(`find_a_hotel`, `accommodation`, ...). Margin + absolute threshold prevents
overconfident single-label calls on unrelated input (Constitution IV).

**Alternatives considered**: English labels (misaligned with Vietnamese inputs),
single threshold without margin (produces confident wrong intents).

## D7 — NER and slot extraction

**Decision**: use `pipeline("token-classification", aggregation_strategy="simple")`
to obtain aggregated word spans with `start`/`end` offsets, map `LOCATION` →
`location` slot candidate (others kept as `entities[]`), and derive travel slots
only through the deterministic parser (D8). Preserve `text`, `start`, `end`,
`score`, raw label. Never label a LOC span as a verified hotel/venue.

**Rationale**: `aggregation_strategy="simple"` handles B-/I- prefix merging and
returns word-level offsets without exposing tokenizer internals; verified label set
is location/person/organization/miscellaneous. Offsets let the UI highlight exact
input evidence.

**Alternatives considered**: manual BIO decoding from `return_offsets_mapping`
(more code, no benefit); using the NER model for dates (it has no DATE label).

## D8 — Temporal and slot parser

**Decision**: implement a deterministic, unit-tested parser with Python stdlib
(`re`, `datetime`, `zoneinfo`) and no third-party dependency.

Supported in v1:
- Absolute: `dd/mm/yyyy`, `dd-mm-yyyy`, `ngày 15 tháng 12`, `15/12`, ISO dates.
- Relative: `hôm nay`, `ngày mai`, `ngày kia`, `tuần sau`, `tuần này`,
  `cuối tuần này`, `tháng sau`, resolved against `Asia/Ho_Chi_Minh` "today".
- Durations: `N đêm`, `N ngày`, `một tuần`, Vietnamese number words `một…mười`.
- Party size: `N người`, `gia đình N người`.
- Budget (optional): `dưới N triệu`, `N triệu`.

Every parse returns `raw_phrase`, `normalized_value`, `status` ∈
`normalized | ambiguous | missing | unsupported`. Invalid calendar dates (31/02)
and unresolved relatives return `ambiguous` + a clarification request; the raw
phrase is never dropped.

**Rationale**: the assignment explicitly separates temporal parsing from NER; a
rule layer is auditable, free, offline, and testable without models. `zoneinfo`
gives correct Vietnam time without `pytz`. Avoiding `dateparser` keeps install
small and behavior predictable (its Vietnamese relative-date coverage is uneven),
and avoids another unpinned transitive dependency.

**Alternatives considered**: `dateparser` (heavier, locale-magical, less
deterministic for tests); LLM slot filling (excluded, Constitution II/VI).

## D9 — Vietnamese word segmentation

**Decision**: do not add `underthesea`, `pyvi`, or another segmenter in v1.

**Rationale**: all three chosen checkpoints consume raw text through their own
subword tokenizers at inference; word segmentation matters for training-time
features or word-level NER aggregation, neither of which is required here.
`underthesea` would add a large dependency and NLP pipeline with Python-version
risk for zero graded benefit. The report mentions segmentation as optional
("if required by the checkpoint's training convention") and no pipeline requires
it.

**Alternatives considered**: `underthesea` (heavy, download-on-first-use, Python
3.13 wheel risk); `pyvi` (unmaintained, last release 2018). Revisit only if the
Phase 3 evaluation shows LOC spans breaking on multi-syllable place names.

## D10 — Model lifecycle and memory

**Decision**: a custom `ModelRegistry` singleton (cached with
`functools.lru_cache(maxsize=1)`) holds an LRU of pipelines capped by
`MYTRAVELHELPER_MAX_LOADED_MODELS` (default **1** after a 2026-12-03 memory test). Eviction
occurs before the next load, drops references, and runs `gc.collect()`. Loading is lazy per
screen action. `torch.set_num_threads()` is capped by config (default
`min(4, cpu_count)`; cloud profile 1). `TOKENIZERS_PARALLELISM=false` is set in the
app entrypoint.

**Rationale**: three base-size checkpoints ≈1.6 GB of weights; naive residency can
exceed the free cloud tier's ~2.7 GB RAM. A bounded registry is deterministic
(unlike relying on unspecified `st.cache_resource` eviction) and keeps the
Methodology screen's honesty claims testable via a `/healthz`-style state readout
(no separate server). A two-model load raised `MemoryError` with other desktop
applications open; the notebook therefore uses one resident model as well.

**Alternatives considered**: `st.cache_resource` per model with no cap (unbounded,
cannot report memory), quantization to int8 (possible optimization after Phase 5
profiling, not needed for correctness), ONNX export (extra pipeline, no benefit for
an assignment).

## D11 — UI architecture

**Decision**: programmatic multipage Streamlit app (`st.navigation` + `st.Page`) with
entrypoint `streamlit_app.py` and pages in `app_pages/`; forms for all inference;
one `st.session_state` namespace (`analysis`, `edits`, `hub_search`); theme via
`.streamlit/config.toml`; small isolated CSS only. All pages render from typed
result contracts; fixture provider is a separate module and every fixture view is
labelled `Preview data`.

**Rationale**: matches Streamlit 1.67 best practice and the approved master plan;
keeps pages thin, state predictable, and allows UI-first development before models
are wired.

**Alternatives considered**: page-per-file automatic multipage (`pages/`) — fine but
less control over navigation labels/icons and shared header; custom React/JS
components — excluded by Constitution VI and assignment scope.

## D12 — Hub search

**Decision**: use `HfApi.list_models(search=..., pipeline_tag=..., sort=..., limit=...,
full=True)` from `huggingface_hub 1.33.0`, no token. Verify the installed signature
contains all four parameters (plus `filter`, `author`, `gated`, `inference`,
`expand`, `token`). Model Lab exposes all four controls; the notebook demonstrates
each filter and prints model IDs, download counts, likes, and tags.

**Rationale**: directly satisfies the assignment's `huggingface_hub` topic and the
report's screening checklist; `full=True` supplies metadata (downloads/likes) used
by the UI without extra requests.

**Alternatives considered**: raw HTTP Hub API (not the required API); `model_info`
per candidate (N extra requests).

## D13 — Testing strategy

**Decision**: `pytest` with three layers.

- **Unit** (no model, fast): temporal parser, clause splitter, sentiment
  aggregation incl. MIXED rule, label mapping incl. failure case, schema
  round-trip, fixture provider, config defaults.
- **UI** (`streamlit.testing.v1.AppTest`): navigation, all eight states on the three
  analysis pages via fixture provider, session-state edit retention, validation.
- **Integration** (`RUN_MODEL_TESTS=1`, opt-in): one smoke per pipeline, plus
  golden-shape checks for canonical Vietnamese inputs; downloads ~1.6 GB once.

A hand-labelled evaluation set of 30–50 Vietnamese samples (sentiment 3-way,
intent 5-way, topics multi-label) lives in `tests/fixtures/eval/` with a
`scripts/evaluate.py` that reports accuracy/macro-F1 and printed examples. The
notebook reports these honestly as a small demonstration evaluation, not benchmark
quality.

**Rationale**: model-free logic is where bugs hide and must run in CI-like
fashion; UI states are contractual; heavy model tests must not block every edit.

**Alternatives considered**: only notebook tests (unverifiable, slow feedback);
mocking `transformers` in integration tests (tests nothing real).

## D14 — Notebook execution

**Decision**: author `notebooks/MyTravelHelper_Exercise_H.ipynb` with `ipykernel`
(installed), add `nbconvert` + `jupyterlab` to `requirements-dev.txt`, and execute
with `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1800`.
Validation: re-open and assert no empty outputs for required sections; record the
execution command and date in the notebook.

**Rationale**: current environment already has `ipykernel`/`nbformat`/`jupyter_client`
but not `nbconvert`; installing it in the dev venv is standard and reproducible.
The model download means a single executed run takes ~5–15 minutes after cache
warm-up.

**Alternatives considered**: VS Code "Run All" (manual, no reproducible command);
`papermill` (extra dependency, no benefit).

## D15 — Exercise A PDF pipeline

**Superseded 2026-12-03:** the user supplied `pdf to submit (do not touch - only copy)/HuggingFaceandStreamlit.pdf`. Copy it unchanged to `Exercise_A_Report.pdf`; inspect rather than rebuild it. The rendering workflow below is historical planning context only.

**Decision**: render the markdown report to styled HTML with `markdown-it-py`
(installed) + a small CSS file, then print to PDF with headless Edge:
`msedge --headless=new --disable-gpu --print-to-pdf="Exercise_A_Report.pdf" file:///.../report.html`.
Fallback: `npx --yes md-to-pdf` (Node 25 available; downloads Chromium) or a
manually exported PDF from VS Code.

**Rationale**: pandoc/wkhtmltopdf are absent; Edge is installed and verified;
`markdown-it-py` is already a transitive dependency. This avoids new heavy Python
PDF stacks. The PDF is then checked for extractable text and page breaks.

**Alternatives considered**: `reportlab` (manual layout, high effort);
`weasyprint` (large native deps, Windows pain); Word manual export (not
automatable, still acceptable fallback for the student).

## D16 — Deployment

**Decision**: deploy the app on Streamlit Community Cloud free tier from a GitHub
repository; select Python 3.12 in Advanced settings; entrypoint
`streamlit_app.py`; dependencies only from pinned `requirements.txt` (dev deps
kept out). Health behavior: first request may spend minutes downloading ~1.6 GB;
UI shows `loading` with a download hint and the Methodology screen documents the
first-run network requirement. A `MYTRAVELHELPER_PROFILE=cloud` env flag caps
model residency and thread count.

**Rationale**: free path required by the assignment; Advanced-settings Python is
the current documented mechanism; lazy loading + cap is the only realistic way to
approach the ~2.7 GB RAM budget with three base models.

**Risks / gates**: (a) cloud build may select the CUDA torch wheel → build time and
disk; mitigate with the CPU index and verify logs. (b) Cold start may take long
enough to look broken → document and show progress. (c) If peak memory still
exceeds the budget, the documented degraded mode loads one model at a time (still
all three features, slower). The user performs GitHub/Streamlit authentication;
the agent supplies exact steps and records the live URL.

**Alternatives considered**: Hugging Face Spaces (assignment publishes to
Streamlit Cloud; Spaces also has memory limits); paid hosting (excluded).

## D17 — Repository and branch strategy

**Decision**: initialize a git repository in this workspace, branch
`main` in the public `HVux-ux/mytravelhelper-exercise-h` repository, conventional
commits, `.gitignore` covering `.venv/`, `__pycache__/`, `.ipynb_checkpoints/`,
`.streamlit/secrets.toml`, `~/.cache/huggingface`-style caches (never inside the
repo), `notebooks/.ipynb_checkpoints/`, and any `*.safetensors`/`*.bin` model
weights. Remote GitHub repository creation and push are user-authenticated steps;
the plan prepares everything up to that boundary. Target PR base is the project's
integration branch if one exists, otherwise the user decides.

**Rationale**: no repository exists yet; the assignment's four deliverables need
version control for the cloud deployment. The user rules require the
`<name>-<feature>` branch naming and forbid pushing straight to `main`.

## D18 — Configuration and secrets

**Decision**: one `src/mytravelhelper/config.py` with dataclass settings read from
env (`MYTRAVELHELPER_*`) and defaults documented in `README.md`; no secrets needed
for the core app. `.streamlit/secrets.toml` is git-ignored and unused unless a
future optional feature needs a token; the notebook states that no token is
required.

## D19 — Risks, assumptions, and mitigation gates

| Risk | Likelihood | Mitigation / gate |
|---|---|---|
| `transformers 5.24.1` cannot load one of the three checkpoints | Medium | Phase 2 smoke test hard gate; fallback checkpoints documented in D3 |
| Cloud free tier OOM with 3 base models | Medium–High | Residency cap, cloud profile, measured peak RAM; degraded one-model mode |
| Cloud cold start too slow / looks dead | Medium | Loading state, download progress text, Methodology note; keep models small |
| Cloud build selects CUDA torch wheel | Medium | CPU extra-index; verify build log; pin `+cpu` if needed |
| NER licence unclear | Low–Medium | Flagged everywhere; weights not redistributed |
| HF pricing/credit statements drift | Medium | Report re-checks official pages on final research date; dated citations |
| Vietnamese sentiment model domain mismatch | Medium | Small travel-domain evaluation set; honest metrics; uncertainty states |
| `PhobertTokenizer` slow tokenizer is slow at inference | Low | Measure in Phase 2; 256-token cap; acceptable for prototype |
| Streamlit reruns recompute inference | Medium | Forms + session_state + tests |

## Resolved open questions

No unresolved clarification items remain. Product/technical choices that the source
documents left open are fixed above: Python/cloud versions (D1), dependency versions
(D2), model stack and fallbacks (D3), thresholds and templates (D6), residency policy
(D10), deployment Python mechanism (D16), PDF toolchain (D15), and notebook execution
(D14). Any later change is recorded by amending this file with a dated decision.
