# MyTravelHelper — Spec Kit Master Plan

> Planning baseline for Exercise A + Exercise H. This document is a planning/specification pack, not a claim that the app, models, notebook, or deployment have already been implemented.

## 0. Product goal

Build **MyTravelHelper**, a Vietnamese-first travel text intelligence application. It must demonstrate free Hugging Face models running locally through `transformers`, with a Streamlit interface. The assignment's paid Hugging Face services are a research/report topic only; the working application must not depend on Inference Providers, paid credits, or a paid Space.

**Definition of done:** a clean setup can install the documented dependencies, download public models on first use, run the Streamlit app, execute all three NLP feature groups, reproduce model smoke tests in the notebook, and expose the app on Streamlit Community Cloud with the live URL recorded in the notebook. Exercise A must be submitted as a PDF; Exercise H must include the notebook, Python source/modules, and `requirements.txt`.

A perfect grade cannot be guaranteed from a plan alone. The best strategy is complete traceability from each assignment requirement to implementation evidence, notebook output, test, and final submission file.

## 1. Assignment coverage and score strategy

### 1.1 Non-negotiable deliverables

| Requirement | Evidence to submit | Priority |
|---|---|---|
| Exercise A: Hugging Face ecosystem, free vs paid | PDF report with sourced overview | P0 |
| Three required Tasks: text classification, zero-shot classification, token classification | PDF explanations of purpose, I/O, models, limitations | P0 |
| `huggingface_hub.HfApi.list_models()` and `search`, `pipeline_tag`, `sort`, `limit` | Report example + notebook search output | P0 |
| Local `transformers.pipeline()` setup, download/cache, CPU/RAM, limitations | Report + reproducible notebook setup | P0 |
| Paid services: plans/credits, Inference Providers, `InferenceClient` vs HTTP, HTTP errors, local comparison, Spaces/Streamlit Cloud | PDF report; no paid hands-on implementation needed | P0 |
| Three application flows | Running app + notebook evidence | P0 |
| Notebook: objectives, requirements, architecture, setup, model descriptions, model search, per-model smoke tests, app run and basic/extended tests | `.ipynb` with executed/saved outputs | P0 |
| Python source/modules and dependency file | `.py` files + `requirements.txt` | P0 |
| No downloaded model cache in submission | `.gitignore` excludes caches and weights | P0 |

### 1.2 The four explicitly scored advanced tasks

The assignment explicitly lists four advanced tasks at **2 points each**. Treat all four as release blockers:

1. **Review sentiment + aspect-based analysis** — positive/negative/neutral overall sentiment and aspect-level evidence such as room, service, price, food, transportation.
2. **Intent classification + entity extraction** — classify requests such as finding a hotel, booking a tour, or asking for directions; extract supported entities/slots such as location and time.
3. **Travel review topic detection** — multi-label topics such as food, accommodation, price, and transportation.
4. **Streamlit Community Cloud deployment** — deploy the working app for free and place the actual public URL in the notebook.

Do not count a static mock screen as completion of an advanced task. UI scaffolding may use clearly labelled sample fixtures during development, but the final notebook must show actual local-model inference for each feature.

### 1.3 Recommended evidence standard

For every feature, keep a compact evidence chain:

`Requirement → model/task choice → input example → actual output → interpretation/limitation → test result → screenshot or notebook cell`

For model claims, record model ID, task tag, supported language, size/weight file, licence status, source/model-card URL, and date checked. Scores emitted by a model must be described as model scores, not calibrated probabilities unless calibration has been evaluated.

## 2. Product scope and user journeys

### Main user journeys

- **Analyze a review:** paste a Vietnamese or supported-language travel review → submit once → inspect overall sentiment → inspect aspect polarity and quoted evidence → optionally inspect topics.
- **Understand a travel request:** paste a travel request → classify intent → extract named entities → normalize temporal phrases separately → edit uncertain slots → see missing information that needs clarification.
- **Explore review topics:** paste a review → receive multiple topic labels → inspect score and supporting sentence → adjust the topic taxonomy/threshold for experiments.
- **Inspect models:** search the public Hub by task and filters → inspect candidate metadata → see which application models are configured/loaded locally.

### Explicit non-goals for this assignment

- No real booking, payment, hotel inventory, maps/directions provider, or external travel API is required.
- No paid Inference Providers calls or paid compute are allowed in the core demo.
- Do not imply NER output is a verified hotel/venue or that intent classification executes the requested action.
- Do not claim that zero-shot classification generates an answer; it ranks user-supplied labels.

## 3. Proposed Streamlit UI skeleton

### 3.1 Visual direction

**Recommended direction: “Travel Editorial Intelligence Dashboard.”**

- Calm, polished travel-research aesthetic: warm neutral canvas, deep ink typography, teal/blue-green primary accent, restrained coral/amber for attention states.
- Clear typography hierarchy, generous spacing, consistent bordered cards, concise helper text, and simple Material Symbols icons.
- Use a small hero header on the overview page; do not fill every page with large stock images.
- Prefer native Streamlit components and theme configuration. Use custom CSS only for small, isolated refinements; do not depend on fragile selectors or JavaScript-heavy components.
- Avoid elaborate animated glassmorphism, custom React widgets, or a design system requiring extensive front-end code. The visual polish should come from spacing, consistent containers, typography, icons, and good information hierarchy.

### 3.2 Navigation and screens

Use the modern Streamlit multipage pattern with `st.navigation` + `st.Page`; keep the entrypoint as `streamlit_app.py` and put page modules in `app_pages/`.

| Screen | Required UI skeleton | Primary result |
|---|---|---|
| **Overview** | Product title/description, local-only badge, model readiness summary, three feature cards, quick-start sample buttons, workflow explanation | User can choose an analysis workflow immediately |
| **Review Intelligence** | Review text area inside a form, sample selector, language choice if supported, analyze button, input length/helper text | Overall sentiment, aspect analysis, evidence snippets |
| **Request Understanding** | Request text area, sample prompts, analyze button, intent result, extracted editable slots, clarification state | Intent + entities + date/time normalization |
| **Topic Explorer** | Review input, topic taxonomy selector/multiselect, threshold control for experiments, analyze button | Ranked multi-label topics with evidence |
| **Model Lab** | Configured-model cards, task/language/size/licence metadata, local load state, Hub search controls (`search`, `pipeline_tag`, `sort`, `limit`) | Demonstrates model discovery and local model lifecycle |
| **Methodology** | Local-vs-hosted explanation, supported tasks, limitations, privacy note, source/model-card links | Makes academic and technical limitations transparent |

The primary report already recommends separate review and travel-request tabs. Topic Explorer is a distinct top-level screen so the third advanced task is obvious to the grader.

### 3.3 Page-level interaction details

**Overview**
- Header: “Understand every journey, one sentence at a time.”
- Status chips: `Local CPU inference`, `No paid API`, and model readiness (do not show “ready” until the model is actually loadable).
- Three large cards: Review Intelligence, Request Understanding, Topic Explorer.
- “Try an example” actions populate the corresponding page input; they must not silently claim to have run a model.

**Review Intelligence**
- Input: `st.text_area` in `st.form`; submit triggers inference only once, not on every keystroke.
- Optional controls: sample review, language, aspect taxonomy (default: room/accommodation, service, price, food, transportation, location).
- Result layout: overall polarity; aspect cards/table with polarity, score, and exact evidence text; mixed sentiment is allowed.
- Show a neutral empty state before submission, loading status during model execution, and error/low-confidence states after execution.

**Request Understanding**
- Input: request text + sample selector.
- Result: top intent and score; entity table with text/type/character offsets where available; normalized slots (location, date, duration, party size, budget only when supported); editable fields for correction.
- Distinguish `extracted`, `normalized`, `missing`, and `needs clarification` states.
- Date/time and duration parsing must be a separate deterministic stage; do not imply a generic NER checkpoint extracts all travel slots.

**Topic Explorer**
- Multi-label topic output, not a single forced category.
- Display label, score, evidence sentence, and a visible threshold/selection explanation.
- Default topic taxonomy: food, accommodation, price, transportation, service, cleanliness, location.

**Model Lab**
- Show configured model cards and model metadata.
- Add a small public Hub search form demonstrating the required `HfApi.list_models()` filters. Public search must not ask for an Access Token.
- Show `Not loaded`, `Loading`, `Loaded`, or `Error` only from actual runtime state; fixture/demo states must be labelled `Preview data`.

**Methodology**
- Explain that public model weights are downloaded and cached locally and inference is CPU-based.
- Explain first-run network requirement and later offline operation only when all required files are cached.
- State that no external inference endpoint is called by the core app.
- Provide limitations: domain shift, Vietnamese spelling/code-switching, max sequence length, NER ontology, uncalibrated scores, CPU latency.

### 3.4 UI state contract

Every analysis page must support these states:

1. `idle` — no input/result; helpful example and instructions visible.
2. `invalid_input` — empty/whitespace-only or over-limit input; clear validation message.
3. `loading` — model load/inference message; do not block the whole page unnecessarily.
4. `success` — structured result rendered from a typed/validated result object.
5. `low_confidence` — show prediction as uncertain and request user review; do not invent a value.
6. `partial_result` — show successfully extracted fields and identify unavailable fields.
7. `model_unavailable` — explain missing download/network/cache issue and provide retry guidance.
8. `inference_error` — safe user-facing error plus technical details in logs, excluding secrets.

The production UI must consume the same result schema regardless of whether the current data source is the real pipeline or a labelled fixture. Keep the mock/fixture adapter isolated so it can be removed or disabled without rewriting UI components.

### 3.5 Streamlit implementation rules

- Prefer `st.navigation`, `st.Page`, `st.form`, `st.form_submit_button`, `st.container(border=True)`, `st.columns`, `st.tabs`, `st.expander`, `st.metric`, `st.dataframe`, `st.bar_chart`, `st.status`, and `st.session_state` where suitable.
- Use `@st.cache_resource` for expensive model/pipeline objects, with lazy loading so visiting a page does not load every large model.
- Keep per-user UI state in `st.session_state`, not mutable module globals.
- Give widgets stable unique keys.
- Render fast page structure first; do not run expensive inference inside hidden tabs or on every rerun.
- Use theme settings in `.streamlit/config.toml` before custom CSS.

## 4. NLP and model architecture baseline

This baseline follows the research report's proposed mapping. Before finalizing dependencies, validate each model card, model revision, language coverage, licence, actual weight size, and compatibility with the pinned Transformers version.

| Feature | Task(s) | Proposed model/component | Notes |
|---|---|---|---|
| Review sentiment | Text Classification | `sanvo/vietnamese-sentiment-phobert` | Validate travel-domain performance; preserve POSITIVE/NEGATIVE/NEUTRAL mapping based on the checkpoint's actual config. |
| Aspect routing | Zero-Shot Classification | `MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7` | Multi-label aspect detection; tune thresholds and inspect wording sensitivity. |
| Request intent | Zero-Shot Classification | Same multilingual mDeBERTa checkpoint | Candidate intents include find hotel, book tour, ask directions, find restaurant, other/unknown. |
| Named entities | Token Classification | `NlpHUST/ner-vietnamese-electra-base` | Verify licence/redistribution status with maintainer; model-card licence is unclear in the provided report. Treat LOC as a candidate span, not a verified destination. |
| Temporal expressions | Deterministic parser | A separately tested date/time/duration parser | NER does not guarantee DATE/TIME or duration/party-size slots. Preserve raw text and ask for clarification when ambiguous. |
| Review topics | Zero-Shot Classification, `multi_label=True` | Same multilingual mDeBERTa checkpoint | Candidate topics: food, accommodation, price, transportation, service, cleanliness, location. |

### Pipeline contracts

Each pipeline returns JSON-serializable data and does not expose raw Transformers objects to the UI.

- `SentimentResult`: `label`, `score`, `language`, `model_id`, `segments[]`, `warnings[]`.
- `AspectResult`: `aspect`, `label`, `score`, `evidence_text`, `start`, `end`, `threshold_used`.
- `IntentResult`: `label`, `score`, `candidate_scores[]`, `is_unknown`, `warnings[]`.
- `EntitySpan`: `text`, `entity_type`, `score`, `start`, `end`, `normalized_value`, `normalization_status`.
- `RequestResult`: `intent`, `entities[]`, `slots{location,start_date,duration_nights,party_size,budget}`, `missing_slots[]`, `needs_clarification[]`, `warnings[]`.
- `TopicResult`: `topics[]` where every topic has `label`, `score`, `evidence_text`, and `threshold_used`.

Aggregation rules:
- Overall sentiment may be `MIXED` when the review contains contradictory aspect/segment polarity; do not force a single dominant polarity without explanation.
- Aspect labels must be tied to evidence snippets. If segmentation or alignment is uncertain, show a warning rather than fabricating a quote.
- Intent must fall back to `unknown/clarify` if no candidate passes a validation-based threshold.
- Preserve extracted raw spans and character offsets. Date normalization must preserve the original phrase.
- Topic detection is multi-label. Do not present the NLI scores as calibrated probabilities.

## 5. Architecture and suggested project structure

```text
MyTravelHelper/
├── streamlit_app.py
├── app_pages/
│   ├── overview.py
│   ├── review_intelligence.py
│   ├── request_understanding.py
│   ├── topic_explorer.py
│   ├── model_lab.py
│   └── methodology.py
├── src/mytravelhelper/
│   ├── config.py
│   ├── schemas/
│   │   ├── results.py
│   │   └── enums.py
│   ├── models/
│   │   ├── registry.py
│   │   ├── hub_search.py
│   │   └── loader.py
│   ├── preprocessing/
│   │   ├── text_normalization.py
│   │   ├── vi_segmentation.py
│   │   └── temporal_parser.py
│   ├── pipelines/
│   │   ├── sentiment.py
│   │   ├── aspect_routing.py
│   │   ├── intent.py
│   │   ├── ner.py
│   │   └── topics.py
│   ├── services/
│   │   ├── analysis_service.py
│   │   └── result_aggregation.py
│   └── ui/
│       ├── components.py
│       ├── state.py
│       └── theme.py
├── notebooks/
│   └── MyTravelHelper_Exercise_H.ipynb
├── tests/
│   ├── unit/
│   ├── integration/
│   └── fixtures/
├── docs/
│   ├── agent-specs/
│   ├── screenshots/
│   └── submission-checklist.md
├── .streamlit/config.toml
├── .gitignore
├── requirements.txt
├── README.md
└── Exercise_A_Report.pdf
```

The exact package layout may be adjusted after repository inspection. Keep UI, model loading, preprocessing, and task pipelines separate. Do not add an unnecessary database or backend service for this assignment.

## 6. Testing and evaluation plan

### 6.1 Model smoke tests (required notebook evidence)

- Hub search returns candidates for each task tag.
- Each selected model downloads or resolves correctly on first run.
- Each pipeline runs on at least one Vietnamese sample and returns the expected schema.
- Repeat each inference after warm-up and record latency.
- Record model ID/revision, library versions, device (`CPU`), warm/cold timings, and peak memory where practical.

### 6.2 Functional test matrix

| Area | Cases that must be tested |
|---|---|
| Sentiment | Positive, negative, neutral, mixed, negation, contrast clause, no diacritics, code-switching, long review |
| Aspect analysis | Room/accommodation, service, price, food, transportation; aspect with no evidence; two aspects in one sentence |
| Intent | Find hotel, book tour, ask directions, restaurant search, unrelated request, ambiguous request, empty input |
| NER | One location, multiple locations, no location, organization/person where supported, spelling variant, offsets and aggregation |
| Temporal parser | Explicit date, relative date, duration (“two nights”), missing date, ambiguous date, timezone/current-date handling |
| Topics | One topic, multiple topics, overlapping labels, no topic above threshold, threshold adjustment |
| UI | All eight UI states, form submission, page navigation, stable session state, repeated reruns, model load error |
| Deployment | Clean cloud build, dependency installation, memory fit, cold start, live app URL, notebook URL recorded |

### 6.3 Evaluation quality upgrades

Create a small hand-labelled travel-text evaluation set and report results honestly. Suggested metrics: macro-F1 for sentiment/intent, entity span precision/recall/F1 for NER, and per-label precision/recall/F1 for topics/aspects. If the dataset is too small for stable metrics, clearly state that this is a demonstration evaluation, show examples, and avoid overstating model quality.

## 7. Notebook and report outline

### Exercise H notebook outline

1. Title, objectives, assignment requirements, and scope.
2. Requirements traceability table.
3. Architecture diagram (Mermaid or rendered image) showing Streamlit → validation/preprocessing → three feature branches → local Transformers pipelines → structured results → UI.
4. Environment setup: Python version, direct system-Python dependency install, CPU PyTorch, `transformers`, `huggingface_hub`, `streamlit`, and optional Vietnamese preprocessing/date parsing libraries.
5. Model discovery with `HfApi.list_models()` demonstrating `search`, `pipeline_tag`, `sort`, and `limit`; print selected candidates and explain why the chosen models were screened in.
6. Selected model table: ID, task, language, size, licence, reason, caveats.
7. Download/cache explanation; show model loading with CPU device and `@st.cache_resource`/lazy loading.
8. Smoke test each model individually with sample data and actual output.
9. Feature 1 implementation and test: sentiment + aspect-based analysis.
10. Feature 2 implementation and test: intent + entity extraction + temporal parsing.
11. Feature 3 implementation and test: multi-label topic detection.
12. Streamlit UI screenshots and run instructions.
13. Functional tests and observed results (including limitations/failures).
14. Deployment steps and actual Streamlit Community Cloud URL.
15. Conclusion, limitations, future work, and references.

Save executed outputs in the submitted notebook. Do not submit a notebook that only contains code cells with no execution evidence.

### Exercise A report audit

The supplied report draft already covers the principal Exercise A topics and proposes the same three feature flows. Before PDF submission:
- Cross-check every dynamic price/credit/Spaces policy against the live official page on the final research date.
- Confirm all citations resolve and match the claims they support.
- Verify the potentially unclear licence for the Vietnamese NER checkpoint; retain the qualification in the report.
- Render the architecture diagram and include readable figure captions.
- Check page breaks, tables, code listings, references, title page, and PDF text extraction.
- Make sure the report PDF is a separate deliverable from the Exercise H notebook.

## 8. Build phases and acceptance gates

### Phase 0 — Requirements + Spec Kit foundation

- Create constitution and traceability checklist.
- Collect independent agent specs, resolve conflicts, and approve one source of truth.
- Generate master `spec.md`, `plan.md`, and `tasks.md` through Spec Kit.
- Gate: no unresolved P0 requirement, no competing model/result contracts, no unclear UI states.

### Phase 1 — UI shell with fixture adapter

- Build navigation, theme, six screens, reusable components, forms, state handling, and all empty/loading/error/success/clarification views.
- Use explicit fixture data labelled “Preview data”; do not claim real model output.
- Gate: each assignment feature can be demonstrated through the UI flow and the real/fixture provider can be swapped without changing page layout.

### Phase 2 — Model registry and local runtime

- Implement Hub search, metadata screening, CPU loader, lazy load, caching, and error mapping.
- Gate: all three chosen model families pass individual local smoke tests; no model cache is committed.

### Phase 3 — NLP pipelines

- Implement preprocessing, sentiment/aspects, intent/NER/temporal slots, and multi-label topics.
- Gate: all feature contracts and fallback/uncertainty states work; evidence spans are preserved.

### Phase 4 — Integration, tests, notebook

- Replace fixture provider with real pipeline service.
- Run functional tests and capture actual notebook outputs/screenshots.
- Gate: all three feature groups work from Streamlit form submit through result rendering; notebook explains and demonstrates every required stage.

### Phase 5 — Deployment + final submission

- Pin dependencies; verify clean install; deploy to Streamlit Community Cloud; record live URL in notebook.
- Finalize Exercise A PDF and inspect both deliverable formats.
- Gate: live deployment works, all required files exist, no model weights/cache/secrets in Git, notebook contains live URL and tests.

## 9. Spec Kit workflow

Use Spec Kit's full SDD path because this is a multi-part graded application. The commands are agent skills, not shell commands. For Codex-style invocation, the official Spec Kit reference documents `$speckit-*` syntax; other agent integrations may use a different prefix.

Recommended sequence:

```text
$ speckit-constitution
$ speckit-specify
$ speckit-clarify
$ speckit-plan
$ speckit-checklist
$ speckit-tasks
$ speckit-analyze
$ speckit-implement   # scoped to one phase at a time
$ speckit-converge
```

Prompt content for the master agent:

**Constitution:** MyTravelHelper is assignment-first, local-first, CPU-first, privacy-conscious, reproducible, and evidence-driven. The core app must use public Hugging Face models locally through Transformers and must not call paid hosted inference. UI and NLP layers are separated by typed JSON-serializable contracts. All uncertain outputs must be marked uncertain; no fabricated entities or travel facts. Every graded requirement must map to a test or notebook/report evidence. Never commit model caches, weights, access tokens, or user secrets.

**Specify:** Build MyTravelHelper as a Vietnamese-first travel text analysis application with a Streamlit interface. Users can analyze travel review sentiment and aspect polarity, classify travel-request intent and extract entities/temporal slots, and detect multiple topics in a review. The app uses free public Hugging Face models running locally with Transformers on CPU. The submission also requires a reproducible notebook, Python modules, requirements file, and a separate Exercise A research PDF. Paid Hugging Face services are researched only. Include transparent limitations and a free Streamlit Community Cloud deployment path.

**Plan:** Use a modular Python package with Streamlit multipage UI, model registry/Hub search, lazy local CPU pipeline loading, deterministic temporal parsing, typed result schemas, fixture adapter for UI-first development, and unit/integration tests. Keep the notebook/report deliverables and deployment constraints in the plan. Profile memory before keeping several models resident; support lazy loading and graceful model-unavailable states.

**Implementation rule:** implement one phase at a time. Do not start all pipelines in a single large run. Run the quality checklist and analyze before code; run converge after each major implementation stage.

## 10. Agent assignments and coordination rules

Agents should write **separate supporting specifications**, not concurrently edit the master Spec Kit `spec.md`, `plan.md`, or `tasks.md`. The lead agent merges these specs, resolves conflicts, and runs the Spec Kit workflow. Full agent briefs are in `agent_briefs/`.

Suggested order:

1. Assignment Auditor — source-of-truth requirement traceability.
2. NLP/Model Architect — task/model choices and pipeline contracts.
3. UI/UX Architect — Streamlit screen map, visual system, state/interaction contract.
4. Runtime/Architecture Engineer — module boundaries, cache/lifecycle, config and resource constraints.
5. QA/Notebook Engineer — notebook evidence, datasets, test matrix, metrics.
6. Deployment/Submission Engineer — Cloud deployment, dependencies, repository hygiene and final packaging.
7. Lead/Integrator — merge, resolve contradictions, create master Spec Kit artifacts, approve gates.

Parallelize agents 1–6 after they receive the same assignment source and this master plan. Do not let two agents own the same output file. Lead reviews all outputs before any implementation begins.

## 11. Final submission checklist

- [ ] Exercise A report exported as a readable PDF.
- [ ] PDF references, pricing dates, licence notes, tables and diagrams checked.
- [ ] Notebook contains all required sections and executed outputs.
- [ ] Model search demonstrates all four required `list_models` filters.
- [ ] Every selected model has an individual CPU smoke test.
- [ ] Sentiment + aspect analysis works on a real review.
- [ ] Intent + entity/temporal extraction works on a real request.
- [ ] Multi-label topic detection works on a real review.
- [ ] Streamlit UI has empty, loading, success, partial, low-confidence and error states.
- [ ] App is deployed on Streamlit Community Cloud and the actual URL is in the notebook.
- [ ] `.py` files, modules, `requirements.txt`, README and notebook are included.
- [ ] Model cache/weights, secrets, tokens, `.venv`, and temporary files are excluded.
- [ ] Clean clone/install/run instructions have been tested.

## References

- Assignment source: the supplied `Exercise.txt` and `exercise_a_technical_research_report.md` in the uploaded assignment material.
- GitHub Spec Kit: https://github.com/github/spec-kit and https://github.github.com/spec-kit/quickstart
- Spec Kit Agentic SDD: https://github.github.com/spec-kit/reference/agentic-sdd.html
- Streamlit best practices: https://docs.streamlit.io/develop/concepts/design/best-practices
- Streamlit layouts and containers: https://docs.streamlit.io/develop/concepts/design/layouts-and-containers
