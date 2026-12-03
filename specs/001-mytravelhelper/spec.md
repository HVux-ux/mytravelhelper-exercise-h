# Feature Specification: MyTravelHelper — Local Hugging Face Travel Text Intelligence

**Feature Branch**: `001-mytravelhelper`

**Created**: 2026-11-28

**Status**: MVP implemented and deployed (2026-12-03)

**Input**: User description: "Build MyTravelHelper, a Vietnamese-first travel text analysis application with Streamlit UI using free Hugging Face models running locally via transformers on CPU, with sentiment/aspect analysis, intent+entity extraction, topic detection, plus the Exercise A research report and Exercise H notebook/submission deliverables"

**Source of truth**: `docs/Exercise.md` (assignment brief), the supplied Exercise A PDF (copied byte-for-byte for submission), and `docs/mytravelhelper_spec_pack/MASTER_PLAN.md` (approved planning pack). Where this specification and those documents disagree, the assignment brief wins and the conflict is resolved in `specs/001-mytravelhelper/plan.md` / `research.md`.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Analyze a travel review for sentiment and aspect polarity (Priority: P1)

A user pastes a trip review (Vietnamese first, English best effort) into the Review Intelligence screen, submits the form once, and receives an overall polarity (POSITIVE / NEGATIVE / NEUTRAL / MIXED) plus aspect-level findings for accommodation, service, price, food, transportation, cleanliness, and location. Each aspect finding carries a polarity, a model score, and the exact input evidence snippet that supports it. This is the first advanced task in the assignment and the primary demonstration of the text-classification task.

**Why this priority**: It is the flagship feature, exercises the required `text-classification` task and the aspect-based advanced task, and is valuable on its own as a review-reading aid.

**Independent Test**: Enter an unambiguously positive review and confirm a POSITIVE overall result with at least one positive aspect and its evidence; then enter the mixed Vietnamese example from the research report and confirm a MIXED overall result with both a positive and a negative aspect.

**Acceptance Scenarios**:

1. **Given** a clearly positive Vietnamese review, **When** the user submits the form, **Then** the result shows POSITIVE overall sentiment with score, model ID, and at least one aspect card whose evidence text is an exact substring of the input.
2. **Given** a review containing "nhưng" contrast ("Phòng sạch và nhân viên thân thiện, nhưng giá hơi cao..."), **When** submitted, **Then** at least one positive and one negative aspect are reported and the overall label is MIXED with an explanation, not silently forced to one polarity.
3. **Given** an empty or whitespace-only input, **When** submitted, **Then** the screen enters `invalid_input` with a clear message and no model is executed.
4. **Given** an input longer than the configured limit, **When** submitted, **Then** the user is warned that the text was truncated to the model limit and sees which portion was analyzed.
5. **Given** an English review while the sentiment checkpoint is Vietnamese-only, **When** submitted, **Then** an explicit language-support warning is shown with the result instead of presenting it as reliable.
6. **Given** a first run with no cached weights or a failed download, **When** the user submits, **Then** the screen enters `model_unavailable` with retry guidance, never a fabricated result.
7. **Given** a model score below the configured confidence threshold, **When** rendered, **Then** the finding is marked `low_confidence` and the user is asked to interpret it rather than shown a confident claim.

---

### User Story 2 - Understand a travel request: intent, entities, temporal slots (Priority: P2)

A user pastes a travel request ("Tìm giúp tôi khách sạn gần Hồ Gươm cho hai đêm từ ngày 15 tháng 12."), submits once, and sees the predicted intent (find hotel, book tour, ask directions, find restaurant, other/unknown), extracted named-entity spans with offsets in an editable table, and normalized slots (location, start date, duration nights, party size, budget). Missing or ambiguous slots are reported as `missing` / `needs clarification` instead of being invented. This covers the required zero-shot and token-classification tasks and the intent/entity advanced task.

**Why this priority**: It is the second advanced task and the only feature that exercises token classification plus the required deterministic temporal handling; it is independently demonstrable.

**Independent Test**: Submit the canonical Hồ Gươm request and confirm intent `find_a_hotel`, a LOC span covering "Hồ Gươm", a start date normalized to the upcoming 15 December with the raw phrase preserved, and duration `2` nights.

**Acceptance Scenarios**:

1. **Given** the canonical request, **When** submitted, **Then** the top intent is `find_a_hotel` with its score and runner-up scores, the location span preserves text and character offsets, and `duration_nights = 2` is derived with its supporting raw phrase.
2. **Given** a request whose top intent score is below the acceptance threshold, **When** submitted, **Then** the result is `unknown`/`needs clarification`, not an arbitrary intent.
3. **Given** a request with no location or no date, **When** submitted, **Then** the relevant slots are `missing` and listed for clarification, while successfully extracted fields are still shown (`partial_result`).
4. **Given** a relative date ("ngày mai", "cuối tuần này"), **When** submitted, **Then** it is resolved against the current date in Asia/Ho_Chi_Minh and the resolved date is clearly labelled as computed from a relative phrase.
5. **Given** an ambiguous or impossible date, **When** submitted, **Then** normalization status is `needs clarification` and the raw phrase is preserved.
6. **Given** an unrelated request ("Thời tiết hôm nay thế nào?"), **When** submitted, **Then** the intent is `unknown`/`other` and the UI does not claim to have executed anything.
7. **Given** the user edits a low-confidence slot in the result table, **When** the form is not re-submitted, **Then** the edited value is retained in `st.session_state` and inference is not silently re-run.

---

### User Story 3 - Detect the topics discussed in a travel review (Priority: P3)

A user pastes a review into the Topic Explorer, optionally adjusts the topic threshold, and receives a ranked multi-label topic list (food, accommodation, price, transportation, service, cleanliness, location) where each topic has a score and a supporting sentence. This is the third advanced task and demonstrates the required zero-shot classification task with `multi_label=True`.

**Why this priority**: It is a separate advanced task with an obvious grader-visible screen, and it reuses a model already needed by P1/P2, so it adds little runtime cost.

**Independent Test**: Submit "Đồ ăn ngon, phòng hơi nhỏ, giá hợp lý và trạm xe buýt ở khá xa." and confirm at least three distinct topics above the default threshold, each with evidence.

**Acceptance Scenarios**:

1. **Given** a review discussing several topics, **When** analyzed, **Then** more than one topic is returned, ranked by score, each with an evidence sentence.
2. **Given** a review with no topic above the threshold, **When** analyzed, **Then** an honest "no topic above threshold" state is shown with the highest observed score and the threshold used.
3. **Given** the user changes the threshold, **When** re-analyzed, **Then** the labeled set changes accordingly and the threshold used is displayed.
4. **Given** overlapping labels (location and transportation), **When** both exceed threshold, **Then** both are shown as separate topics rather than collapsed arbitrarily.
5. **Given** scores from the NLI model, **When** displayed, **Then** they are labelled model scores, not calibrated probabilities.

---

### User Story 4 - Deploy the app free on Streamlit Community Cloud (Priority: P4)

The user (or grader) opens the live public URL of the app, runs all three feature flows against real local-model inference, and the notebook records the URL. This is the fourth advanced task and proves the free deployment path from the assignment.

**Why this priority**: It converts the local demo into graded, reproducible evidence; it depends on P1–P3 working and therefore comes last among the feature stories.

**Independent Test**: Open the recorded URL in a fresh browser session, run one review analysis and one request analysis, and confirm real model output plus a cold-start status message instead of an error.

**Acceptance Scenarios**:

1. **Given** a clean GitHub repository connected to Streamlit Community Cloud, **When** the app builds, **Then** it installs from pinned `requirements.txt` without interactive input and starts successfully.
2. **Given** the deployed app, **When** a user runs all three features, **Then** each returns real model output within the documented memory budget, or a documented degraded state is shown.
3. **Given** the deployment, **When** inspecting the repository and app logs, **Then** no access token, secret, or model weight is present.
4. **Given** a successful deployment, **When** the notebook is rendered, **Then** it contains the actual live URL and the date it was verified.

---

### User Story 5 - Discover and inspect the models with the Hub API (Priority: P5)

A user opens the Model Lab and searches the public Hugging Face Hub by `search`, `pipeline_tag`, `sort`, and `limit`, inspects candidate metadata (model ID, task, language, size, licence), and sees the app's configured models with their real local runtime state (`Not loaded`, `Loading`, `Loaded`, `Error`). This evidences the required `huggingface_hub` search topic and makes model choice transparent.

**Why this priority**: It is required notebook/report evidence and makes model provenance auditable, but it does not gate the three NLU features.

**Independent Test**: Run a Hub search for `pipeline_tag="text-classification"`, sorted by downloads, limited to 5 results, and confirm the returned IDs, download counts, and task tags render; then confirm the configured models show `Not loaded` before use and `Loaded` after use.

**Acceptance Scenarios**:

1. **Given** the Model Lab search form, **When** the user searches by the four required filters, **Then** the results come from `HfApi.list_models()` and each row shows model ID, pipeline tag, downloads/likes, and size metadata where available.
2. **Given** a public search, **When** executed without an access token, **Then** it succeeds and the UI states that no token is required.
3. **Given** a configured model not yet used, **When** the Model Lab renders, **Then** its state is `Not loaded`; after a real inference the state becomes `Loaded` only from actual runtime state.
4. **Given** a failing model load, **When** it is inspected, **Then** the state is `Error` with safe retry guidance and technical detail in logs only.
5. **Given** preview/fixture data is displayed anywhere, **When** rendered, **Then** it is explicitly labelled `Preview data`.

---

### Edge Cases

- Empty, whitespace-only, emoji-only, or control-character-only input.
- Input beyond the configured character/token limit (long review, repeated text).
- Vietnamese without diacritics, mixed Vietnamese/English code-switching, misspellings, telex/VNI input.
- Negation ("không ngon"), contrast ("nhưng", "tuy nhiên"), and two polarities in one clause.
- Reviews with no aspect evidence above threshold; contradictory aspect polarities.
- Requests with multiple locations, organization/person entities where the NER model predicts them, overlapping spans, subword-boundary spans.
- Relative/ambiguous/impossible dates ("tuần sau", "31/02", "Tết"), missing duration unit, "hai đêm" written as digits or words.
- First-run download failure, offline mode with incomplete cache, corrupted cache entry, Hub rate limiting (429).
- Hugging Face Hub search returning zero results for a filter combination.
- Model load failure (missing sentencepiece, incompatible checkpoint config, unknown `id2label` mapping) — must fail loudly, not guess labels.
- Long-running inference exceeding the UI's loading expectations.
- Multiple concurrent sessions on the free cloud tier competing for the same process memory.
- Streamlit reruns: inference must not run on every keystroke; widgets must have stable keys; session state must not leak between analyses.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST provide a Streamlit multipage UI with an Overview screen and dedicated screens for Review Intelligence, Request Understanding, Topic Explorer, Model Lab, and Methodology, using `st.navigation`/`st.Page` with `streamlit_app.py` as the entrypoint.
- **FR-002**: Analysis MUST run only after explicit form submission (`st.form` + submit button), never on every keystroke or on page load.
- **FR-003**: The system MUST classify review sentiment into positive, negative, neutral, and MIXED aggregate, using a local text-classification pipeline, and MUST show label, score, model ID, and language-support status.
- **FR-004**: The system MUST detect aspects with zero-shot multi-label classification over a documented taxonomy and MUST attach an exact evidence snippet with character offsets to every aspect finding; findings below threshold MUST be marked uncertain.
- **FR-005**: The system MUST classify travel-request intent over a documented candidate list (find hotel, book tour, ask directions, find restaurant, other) and MUST fall back to unknown/clarify when the top score is below the configured acceptance threshold.
- **FR-006**: The system MUST extract named entities with a local token-classification pipeline, aggregate subwords into spans, preserve text plus character offsets, and expose at least location (LOC) as a slot candidate; the UI MUST NOT present a LOC span as a verified venue.
- **FR-007**: The system MUST normalize temporal expressions with a deterministic, separately tested parser (absolute and relative dates, durations, party size, budget where supported) and MUST preserve the raw phrase and mark ambiguity as `needs clarification`.
- **FR-008**: The system MUST detect multiple topics in a review with zero-shot multi-label classification, returning ranked labels, scores, evidence sentences, and the threshold used.
- **FR-009**: Every analysis MUST return a typed, JSON-serializable result object following the contracts in `specs/001-mytravelhelper/contracts/`; UI code MUST NOT receive raw model objects.
- **FR-010**: The system MUST expose a model-inspection screen that calls `HfApi.list_models()` with the four required filters (`search`, `pipeline_tag`, `sort`, `limit`) and displays candidate metadata without requiring an access token.
- **FR-011**: Models MUST be loaded lazily on first use, cached per configured residency limit (default one resident after measured local memory pressure; configurable), and their UI state MUST be derived only from actual runtime state.
- **FR-012**: Every analysis screen MUST implement the eight-state contract: `idle`, `invalid_input`, `loading`, `success`, `low_confidence`, `partial_result`, `model_unavailable`, `inference_error`.
- **FR-013**: The core inference path MUST NOT call paid hosted inference (Inference Providers, endpoints, paid Spaces, paid credits) and MUST NOT require an access token for public model search, download, or inference.
- **FR-014**: `.gitignore` and the submission process MUST exclude model caches/weights, virtual environments, notebook checkpoints, secrets, and temporary files.
- **FR-015**: The repository MUST contain a pinned `requirements.txt`, run instructions in README, and MUST install/run from a clean environment; Streamlit Cloud Python version MUST be declared and verified at deploy time.
- **FR-016**: The system MUST include a Jupyter notebook (`notebooks/MyTravelHelper_Exercise_H.ipynb`) with executed outputs covering objectives, requirement traceability, architecture diagram, environment setup, model discovery, model table, download/cache explanation, per-model smoke tests with real outputs and timings, the three feature demonstrations, UI screenshots, functional test results/limitations, deployment URL, and conclusion/references.
- **FR-017**: The submission MUST include a separate Exercise A research PDF whose claims are traced to cited sources, whose dynamic pricing/credit/Spaces statements are re-checked on the final research date, whose NER licence uncertainty is retained, and whose diagrams/figures render readably.
- **FR-018**: The application MUST be deployed on Streamlit Community Cloud (free tier), and the live URL plus verification date MUST be recorded in the notebook.
- **FR-019**: The project MUST provide automated tests: unit tests for pure logic (temporal parsing, aggregation, label mapping, schema serialization), integration tests for each pipeline gated behind an opt-in flag, and Streamlit `AppTest` tests covering the eight UI states.
- **FR-020**: Model, download, network, and inference failures MUST map to `model_unavailable` or `inference_error` states with safe user-facing messages and secret-free diagnostics.
- **FR-021**: Input MUST be validated (1–2000 characters after trimming) with explicit `invalid_input` handling and truncation warnings for over-limit input.
- **FR-022**: The UI MUST state per-model language support (Vietnamese-first, English best effort), and MUST warn when a model is applied outside its reliable language coverage.
- **FR-023**: Thresholds (aspect/topic label threshold, intent acceptance threshold, low-confidence threshold) MUST be configurable in one place with documented defaults.
- **FR-024**: Logging MUST exclude tokens, secrets, and full user input by default, and MUST NOT expose raw model objects; user-facing error text MUST be reviewed for information leakage.
- **FR-025**: The UI MUST clearly distinguish the three assignment advanced tasks and MUST include a Methodology screen documenting local-vs-hosted trade-offs, limitations, privacy, and model/source links.

### Non-Functional Requirements

- **NFR-001 (Reproducibility)**: A clean checkout plus `requirements.txt` install plus first run MUST download public models and execute a documented smoke test without manual patching.
- **NFR-002 (Performance)**: Warm end-to-end review analysis SHOULD complete within 15 s and request analysis within 20 s on the reference laptop CPU (16 threads available, torch threads capped by config); cold load time is reported separately and MUST NOT be presented as inference latency.
- **NFR-003 (Memory)**: Peak resident memory MUST be measured per screen; with the residency cap the app SHOULD fit within the free cloud tier's ~2.7 GB RAM budget; a documented degraded mode exists if profiling exceeds it.
- **NFR-004 (Privacy)**: Input text MUST NOT be sent to third-party inference services by the core app; the notebook MUST NOT contain user tokens or personal data.
- **NFR-005 (Accessibility/UX)**: Interactive controls MUST have visible labels, results MUST be readable without color alone, and the desktop-first layout MUST remain usable at laptop widths.
- **NFR-006 (Licence/attribution)**: Each selected model's licence and source MUST be recorded; unclear licences (notably the Vietnamese NER checkpoint) MUST remain flagged in notebook, report, and UI metadata.

### Key Entities

- **AnalysisScope**: Which feature is being exercised — review sentiment/aspects, request understanding, or review topics.
- **ReviewAnalysis**: Overall sentiment label (POSITIVE/NEGATIVE/NEUTRAL/MIXED), overall score, language status, model ID, segment findings, warnings.
- **AspectFinding**: Aspect label, polarity, score, evidence text, start/end offsets, threshold used, uncertainty flag.
- **RequestAnalysis**: Intent (label, score, candidate scores, unknown flag), entity spans, normalized slots, missing slots, clarification list, warnings.
- **EntitySpan**: Text, entity type (LOC/PER/ORG/MISC), score, start/end offsets, normalized value, normalization status.
- **TravelSlots**: Location, start date, duration nights, party size, budget — each with extracted/normalized/missing/needs-clarification status and raw phrase.
- **TopicFinding**: Topic label, score, evidence sentence, threshold used.
- **ModelDescriptor**: Model ID, pipeline task, revision, language coverage, weight size, licence status, source/model-card URL, configured device.
- **ModelRuntimeState**: Not loaded / Loading / Loaded / Error, plus last load duration and error class.
- **AnalysisWarning**: Code, user-facing message, and whether the result is degraded.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: All three feature groups produce structured results from real local CPU models for at least 5 canonical Vietnamese inputs each, with zero reliance on fixtures in the final demonstration.
- **SC-002**: The notebook contains an executed cell for every required assignment section, including four `list_models` filters, one individual smoke test per selected model, and three feature demonstrations with actual outputs (no empty outputs).
- **SC-003**: Warm review analysis completes in ≤ 15 s and request analysis in ≤ 20 s on the reference laptop; measured cold/warm timings and peak memory are recorded.
- **SC-004**: With the residency cap, measured peak memory stays within the free cloud tier budget; otherwise the documented degraded mode is demonstrated and explained.
- **SC-005**: 100% of graded assignment bullets (A and H, including four advanced tasks) map to a named artifact or test in the requirement-traceability checklist, with no "plan only" entries.
- **SC-006**: The app is reachable at a recorded public URL and all three features work there after a cold start.
- **SC-007**: `pytest` passes for unit and AppTest suites; model integration tests pass when `RUN_MODEL_TESTS=1`; failures and limitations are reported honestly.
- **SC-008**: The eight UI states each have a passing automated or recorded manual check.
- **SC-009**: A clean environment installs pinned dependencies and runs the app on the documented Python version; no model weights, caches, secrets, or tokens appear in the repository or notebook.
- **SC-010**: The Exercise A PDF opens, has extractable text, includes all required topics and the proposed processing flows, and its pricing/credit statements carry the research date.

## Assumptions

- The grader accesses the submitted notebook, the Exercise A PDF, the repository, and the live Streamlit URL; no separate demo session is available.
- The user has internet access for the first model download; subsequent runs can work from cache, but this is documented rather than guaranteed.
- Public Hugging Face models and the Hub API remain reachable without an access token; if a model becomes gated, a documented alternative is used and flagged.
- The user owns the GitHub and Streamlit Community Cloud accounts required for deployment; the agent prepares artifacts and instructions, while authentication and the final click-through remain user actions.
- Vietnamese is the primary evaluation language; English support is best effort and clearly labelled as such.
- Models are used locally for educational analysis; no output is treated as booking, navigation, or recommendation truth.
- The baseline models named in the constitution are provisional pending the Phase 2 CPU smoke test and may be replaced with another documented small model if loading or quality fails.
- Scope excludes real bookings, payments, hotel inventory, maps/routing, authentication, multi-user accounts, a database, and any paid Hugging Face usage.
