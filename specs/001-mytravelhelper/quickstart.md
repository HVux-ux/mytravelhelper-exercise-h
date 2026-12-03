# Quickstart & Validation Guide — MyTravelHelper

**Feature**: `001-mytravelhelper` | **Date**: 2026-11-28

Use this guide to prove the feature end to end. It is a validation/run guide, not an
implementation spec: field-level detail lives in
[data-model.md](./data-model.md) and [contracts/](./contracts/).

## Prerequisites

- Windows 11 (reference machine) or Linux; Python **3.13.x** locally (verified
  3.13.7). Cloud deploy uses Python 3.12 selected in Streamlit Advanced settings.
- ~3 GB free disk for the three model checkpoints (~1.63 GB weights + cache
  metadata) and ~1 GB for the virtual environment.
- Internet on first run (Hugging Face public download, no token required).
- Optional: GitHub + Streamlit Community Cloud accounts (user-authenticated) for the
  advanced deployment task.

## 1. Install and configure (clean environment)

From the repository root:

```bash
py -m venv .venv
. .venv/Scripts/activate          # Windows Git Bash; Linux/macOS: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt   # torch (CPU index), transformers, hub, sentencepiece, streamlit
pip install -r requirements-dev.txt  # pytest, nbconvert, jupyterlab (local only)
```

Expected: install completes; `python -c "import torch, transformers, streamlit; print(torch.__version__, transformers.__version__, streamlit.__version__)"`
prints the pinned versions and `torch.cuda.is_available()` may be True but the app
still uses CPU. Expected versions: torch 2.6.0 (+cpu), transformers 5.24.1,
streamlit 1.67.0.

Validation: `pip check` reports no broken requirements.

## 2. Run the app locally

```bash
streamlit run streamlit_app.py
```

Expected: `http://localhost:8501` opens the Overview page; status chips show
`Local CPU inference` and `No paid API`; configured models show `Not loaded`;
navigating the six pages is instant and performs no inference.

## 3. Model smoke validation (first real inference)

On Review Intelligence, submit the canonical mixed review:

> Phòng sạch và nhân viên thân thiện, nhưng giá hơi cao. Bữa sáng ngon, xe đưa đón
> đến sân bay khá bất tiện.

Expected:
1. `loading` appears with a model-download hint on first run; the download is
   ≈1.63 GB total across the three models.
2. A `ReviewAnalysis` renders (schema `contracts/results.schema.json`): overall
   label with score; aspect cards with evidence text that is an exact substring of
   the input; at least one positive and one negative finding; `MIXED` when the rule
   applies.
3. Model Lab now shows the sentiment model `Loaded`; other models remain
   `Not loaded` until used.
4. Re-submitting the same text is materially faster (warm inference) — record both
   timings for the notebook.

Then validate Feature 2 with:

> Tìm giúp tôi khách sạn gần Hồ Gươm cho hai đêm từ ngày 15 tháng 12.

Expected: `RequestAnalysis` with intent `find_a_hotel` (or `unknown` + clarification
if below threshold, which is honest), a `LOCATION` entity covering "Hồ Gươm" with
offsets, `duration_nights = 2`, start date normalized to the upcoming 15 December
(or `needs_clarification` if already past and ambiguous), raw phrases preserved.

Then Feature 3 with:

> Đồ ăn ngon, phòng hơi nhỏ, giá hợp lý và trạm xe buýt ở khá xa.

Expected: `TopicAnalysis` with at least three topics above the default threshold and
one evidence sentence each; changing the threshold and pressing "Phân tích lại"
changes the set and displays the threshold used.

## 4. Automated tests

```bash
pytest -q                              # unit + UI (fixture provider); no model download
RUN_MODEL_TESTS=1 pytest -q tests/integration   # real CPU pipelines; downloads models
```

Expected: all unit/UI tests pass; integration tests pass on the reference machine and
report per-model load/inference timings. A failed integration test blocks the phase
gate — report it, do not skip silently.

## 5. Evaluation set (honest quality check)

```bash
python scripts/evaluate.py --split sentiment,intent,topics
```

Expected: metrics for the hand-labelled 30–50 sample set (accuracy/macro-F1 and
per-label counts), plus printed examples. The notebook reports these numbers with the
sample size and states this is a demonstration evaluation, not benchmark quality.

## 6. Notebook evidence

```bash
jupyter nbconvert --to notebook --execute --inplace \
  --ExecutePreprocessor.timeout=1800 \
  notebooks/MyTravelHelper_Exercise_H.ipynb
```

Expected: notebook executes end to end with saved outputs covering: objectives,
traceability, architecture, environment setup, `HfApi.list_models` with all four
filters, selected-model table, cache/download explanation, one smoke test per model
with real output and timing, the three feature demos, UI screenshots, test results,
deployment URL, and conclusion/references. Re-open and verify no required section is
empty.

## 7. Exercise A PDF

Copy the supplied `pdf to submit (do not touch - only copy)/HuggingFaceandStreamlit.pdf`
to `Exercise_A_Report.pdf` without editing the source. Verify matching SHA-256 hashes.

Expected: `Exercise_A_Report.pdf` exists, opens, has extractable text, includes
all Exercise A sections, dated pricing/credit statements, the NER licence
qualification, rendered diagrams, and a reference list. Check page breaks and tables.

## 8. Repository hygiene scan

```bash
git status --short
git ls-files | grep -Ei '(\.safetensors|\.bin$|\.venv|__pycache__|ipynb_checkpoints|secrets\.toml)' || echo "clean"
grep -RIn --exclude-dir=.git -E 'hf_[A-Za-z0-9]{20,}' . || echo "no token patterns"
```

Expected: no model weights, caches, virtual environments, notebook checkpoints,
secrets, or token strings are tracked or present. `.streamlit/secrets.toml` is absent
(no secret needed).

## 9. Deployment validation (advanced task 4)

1. Create the GitHub repository and push branch `HoangVuux-mytravelhelper`
   (user-authenticated action).
2. In Streamlit Community Cloud: **New app** → select repo/branch →
   entrypoint `streamlit_app.py` → **Advanced settings** → Python **3.12** (or the
   closest supported version) → Deploy.
3. Wait for build; confirm logs install the pinned requirements and no token prompt
   appears.
4. Open the live URL in a fresh session; run the three canonical inputs from §3;
   confirm real model output, `loading` state on first request, and no OOM restart.
5. Record the URL, deployment date, and observed cold-start time in the notebook §14.

Expected: live URL reachable; all three features return real results; the notebook
contains the URL. If memory exceeds the free tier budget, switch to the documented
cloud profile (residency 1), redeploy, re-verify, and record the degraded behavior.

## 10. Definition of done (validation checklist)

- [ ] Clean install works from pinned requirements.
- [ ] App runs locally with all six screens and all eight UI states reachable.
- [ ] Three feature groups return real local-model results with evidence.
- [ ] `pytest` (unit + UI) passes; integration tests pass with `RUN_MODEL_TESTS=1`.
- [ ] Notebook executed with outputs for every required section.
- [ ] Evaluation metrics recorded honestly with sample size.
- [ ] Exercise A PDF generated and verified.
- [ ] Live Streamlit URL recorded; deployment verified after cold start.
- [ ] No weights, caches, secrets, or tokens in the repository or submission.
- [ ] Requirement traceability matrix in `plan.md` has no unverified "planned" rows
      left at submission time.
