# UI State Contract — MyTravelHelper

**Feature**: `001-mytravelhelper` | **Date**: 2026-11-28 | **Applies to**: all analysis pages

This contract is binding for both the real analysis provider and the fixture
provider. A page is not "done" until every state below is implemented and covered by
an `streamlit.testing.v1.AppTest` test (fixture provider) or a recorded manual check
(real provider, where model download makes CI impractical).

## 1. States

| State | Entered when | Required UI | Forbidden |
|---|---|---|---|
| `idle` | page opens, or new page without a result | form with labeled input, sample selector, short instructions, submit button; neutral placeholder ("Kết quả sẽ hiện ở đây") | any fabricated result, any score |
| `invalid_input` | submit with empty/whitespace/too-short input, or over hard limit | inline validation message naming the problem and the 1–2000 char rule; input preserved | running inference; clearing the input |
| `loading` | valid submit, model loading/inference running | status container naming the current stage ("Đang tải mô hình...", "Đang phân tích..."), spinner, form disabled or submit debounced | partial results, fabricated values |
| `success` | result returned and no warning with `degraded=true` | full structured result per result contract; model ID; elapsed time; threshold used | unlabeled fixture data |
| `low_confidence` | result returned but any primary label score < configured floor | same result plus explicit uncertainty banner and the score that triggered it | presenting the label as fact |
| `partial_result` | some slots/topics unavailable, below threshold, or unsupported | available fields rendered normally; unavailable fields marked "Chưa xác định"/"Cần làm rõ" with reason | inventing the missing values |
| `model_unavailable` | model load/download/cache failure, offline with incomplete cache | safe explanation, retry button, first-run download hint (~1.6 GB), link to Methodology | traceback, raw exception, token values |
| `inference_error` | unexpected inference exception | safe error summary, retry, "chi tiết trong log" note | full stack trace in the browser |

Additional acceptable transition for a `success` result whose `language_status` is
`best_effort`/`unsupported`: render the result with a language warning banner; do not
downgrade to `inference_error`.

## 2. Page matrix

| Page | States that MUST be reachable |
|---|---|
| Overview | `idle`; model readiness (`not_loaded` / `loading` / `loaded` / `error`); sample buttons populate target page and do not claim a run |
| Review Intelligence | all 8 |
| Request Understanding | all 8 (uses `partial_result` heavily for slots) |
| Topic Explorer | `idle`, `invalid_input`, `loading`, `success`, `low_confidence`, `model_unavailable`, `inference_error`; a `success` with empty `topics` + populated `below_threshold` is the "no topic above threshold" state |
| Model Lab | `idle`, `loading` (Hub search in flight), `success`, `inference_error` (Hub call failed); runtime states for each configured model |
| Methodology | static content only; MUST include limitations, privacy, local-vs-hosted, source links, first-run network note |

## 3. Submission and rerun rules

1. Inference runs only from an explicit `st.form_submit_button` press, never on
   rerun, navigation, or widget change.
2. Widgets carry stable keys (see §5) so navigation does not reset inputs.
3. Results are stored in `st.session_state["analysis"][page_key]`; leaving and
   returning to a page re-renders the stored result without re-running inference.
4. Changing a threshold/control does not silently re-analyze; a visible
   "Phân tích lại" action is required, and the result records the threshold used.
5. A new submit replaces the previous result for that page only.
6. Fixture results are stored with `fixture_data=true` and MUST render with a
   persistent `Preview data` badge; switching to the real provider clears fixtures.

## 4. Fixture provider rules

- `FixtureProvider` implements the same method signatures and returns the same result
  contracts as `AnalysisService`.
- Fixture payloads live in `tests/fixtures/` and are validated against
  `contracts/results.schema.json` in a unit test.
- Fixtures are selectable only when `MYTRAVELHELPER_PROVIDER=fixture` (default
  `real` in production deployment) and the UI badge is non-dismissible.
- A fixture MUST NOT claim a `loaded` model state; runtime state always comes from the
  registry, so the UI truthfully shows `not_loaded` while showing `Preview data`.
- Tests assert that removing the fixture provider leaves page layout intact.

## 5. Keys and state names

| Purpose | Key |
|---|---|
| Provider selection | env `MYTRAVELHELPER_PROVIDER` ∈ `real` \| `fixture` (default `real`) |
| Review input / result | `review.input`, `analysis.review` |
| Request input / edits / result | `request.input`, `request.slot_edits`, `analysis.request` |
| Topics input / threshold / result | `topics.input`, `topics.threshold`, `analysis.topics` |
| Model Lab search | `hub.search`, `hub.pipeline_tag`, `hub.sort`, `hub.limit`, `hub.results` |
| Runtime state snapshot | `models.runtime` (read from registry, never written by pages) |
| Widgets | stable keys prefixed by page, e.g. `review_text_area`, `review_sample_select`, `review_submit` |

## 6. Error-message policy

- User-facing messages are short, in Vietnamese, and explain the next action.
- Technical detail (exception class, model id, cache path) goes to server logs with
  input redacted; never include access tokens, request headers, or full user text.
- `model_unavailable` distinguishes: download failure, offline + incomplete cache,
  incompatible checkpoint/config, and missing runtime dependency (e.g.
  `sentencepiece`), with a distinct retry hint per cause.
- `inference_error` never shows a stack trace; a log correlation id may be shown.

## 7. Accessibility and layout requirements

- Every input/select/button has a visible label or `label_visibility="visible"`
  equivalent; icon-only controls carry `help`.
- Results are not conveyed by color alone: sentiment/polarity badges include text.
- Tables expose column headers and are sortable/scrollable on laptop widths.
- Desktop-first layout (1440–1920 px) that remains usable at ≥ 1024 px; no horizontal
  scrolling for primary results.
- Loading and result transitions announce text, not only spinners.

## 8. Test hooks (AppTest)

The UI tests exercise, at minimum:

1. `idle` on first load of each analysis page.
2. `invalid_input` for empty, whitespace-only, and over-limit input.
3. `loading` is represented by the status element (fixture provider can simulate a
   slow provider; the assertion is on presence/absence of result, not timing).
4. `success` with a complete fixture.
5. `low_confidence` with a below-floor fixture.
6. `partial_result` with a missing-slot fixture.
7. `model_unavailable` by injecting a failing fake loader.
8. `inference_error` by injecting a raising fake provider.
9. Slot edit retention: edit a value, navigate away and back, value persists and
   inference was not re-run.
10. Fixture badge presence whenever `fixture_data=true`.
