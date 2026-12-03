# Phase 1 Data Model — MyTravelHelper

**Feature**: `001-mytravelhelper` | **Date**: 2026-11-28

This document defines the domain entities, their fields, invariants, and state
transitions. It is the source for `src/mytravelhelper/schemas/` dataclasses and for
`contracts/results.schema.json`. No field here exposes a raw `transformers` object;
everything listed is JSON-serializable. All field names are snake_case.

## Conventions

- **Scores** are model scores in `[0.0, 1.0]` and MUST be described as model scores,
  never calibrated probabilities.
- **Offsets** are 0-based Python string indices into the exact user input after the
  normalization phase; `[start, end)` semantics; `input[start:end] == evidence_text`.
- **Dates** serialize as ISO `YYYY-MM-DD`; datetimes include the `Asia/Ho_Chi_Minh`
  offset only when a time component is meaningful.
- **Nulls** are explicit keys with `null`, never omitted, in JSON.
- **Round-trip**: every result type has `to_dict()` and a schema test asserting
  `json.loads(json.dumps(result.to_dict()))` is structurally identical.
- **Persistence**: results live in `st.session_state` only; no database, no disk
  cache of user text beyond the notebook's fixed examples.

## Enumerations

```text
SentimentLabel   = POSITIVE | NEGATIVE | NEUTRAL | MIXED | UNKNOWN
PolarityLabel    = POSITIVE | NEGATIVE | NEUTRAL | UNKNOWN      # segment/aspect level
AspectId         = accommodation | service | price | food | transportation | cleanliness | location
IntentId         = find_a_hotel | book_a_tour | ask_for_directions | find_a_restaurant | other | unknown
TopicId          = food | accommodation | price | transportation | service | cleanliness | location
EntityType       = LOCATION | PERSON | ORGANIZATION | MISC | UNKNOWN
SlotStatus       = extracted | normalized | missing | needs_clarification | unsupported
LanguageSupport  = supported | best_effort | unsupported
RuntimeState     = not_loaded | loading | loaded | error
UIState          = idle | invalid_input | loading | success | low_confidence | partial_result | model_unavailable | inference_error
WarningCode      = input_truncated | low_confidence | language_unsupported | model_load_failed |
                   download_failed | inference_failed | no_candidate_above_threshold |
                   ambiguous_date | missing_slot | fixture_data | clause_parse_fallback |
                   label_mapping_error | offline_cache_incomplete
```

## Entity: ModelDescriptor

Metadata for a configured model (static config, not runtime).

| Field | Type | Required | Rules |
|---|---|---|---|
| `model_id` | string | yes | HF repo id (`org/name`), non-empty |
| `task` | `text-classification` \| `zero-shot-classification` \| `token-classification` | yes | must match the pipeline used |
| `revision` | string | yes | pinned commit hash or `main` recorded with the resolved commit in notebook |
| `display_name` | string | yes | UI label |
| `languages` | list[LanguageSupport] + language codes | yes | per-model, e.g. `["vi"]`, `["vi","en",...]`; drives FR-022 warnings |
| `weight_size_mb` | number | yes | from Hub metadata (verified sizes in research D3) |
| `licence` | string \| null | yes | `null` = unverified; must render as "licence unverified" |
| `licence_verified` | boolean | yes | `false` for the NER checkpoint |
| `source_url` | string (URL) | yes | model card |
| `max_tokens` | integer | yes | 256 for sentiment; 512 for NLI/NER |
| `parameters_m` | number \| null | no | planning estimate |
| `notes` | string | no | limitations |

Relationships: one `ModelDescriptor` per entry in `AppSettings.models`; consumes
`HubModelSummary` candidates during discovery but is not derived from them at runtime.

## Entity: ModelRuntimeState

Live state of one model in this process.

| Field | Type | Required | Rules |
|---|---|---|---|
| `model_id` | string | yes | FK → `ModelDescriptor.model_id` |
| `state` | `RuntimeState` | yes | only ever set from real load/evict/error events; fixtures may never set `loaded` |
| `loaded_at` | datetime \| null | yes | null unless `loaded` |
| `load_duration_ms` | number \| null | yes | measured cold load |
| `error_class` | string \| null | yes | safe class name only, no traceback/credentials |
| `error_message` | string \| null | yes | user-safe message |
| `last_used_at` | datetime \| null | yes | drives LRU eviction |

Invariants: at most `AppSettings.max_loaded_models` entries may be `loaded`; eviction
transitions the least-recently-used `loaded` → `not_loaded`. UI reads this entity;
it MUST NOT infer state from widgets or fixtures.

## Entity: AppSettings

| Field | Type | Default | Rules |
|---|---|---|---|
| `profile` | `local` \| `cloud` | `local` | env `MYTRAVELHELPER_PROFILE`; cloud caps residency/threads |
| `max_loaded_models` | integer | 1 (measured safe default) | ≥ 1; −1 invalid |
| `torch_threads` | integer | `min(4, cpu_count)` (cloud 1) | ≥ 1 |
| `max_input_chars` | integer | 2000 | 1 ≤ value ≤ 20000; over-limit → truncation warning |
| `aspect_threshold` | number | 0.50 | `(0,1)` |
| `topic_threshold` | number | 0.50 | `(0,1)` |
| `intent_min_score` | number | 0.55 | `(0,1)` |
| `intent_min_margin` | number | 0.10 | `[0,1)`; top1−top2 |
| `sentiment_low_confidence` | number | 0.60 | `(0,1)` |
| `language_default` | `vi` \| `en` | `vi` | UI default only |
| `device` | `cpu` \| `auto` | `cpu` | core path must use CPU; `auto` is opt-in experimental |
| `models` | list[ModelDescriptor] | three baselines | non-empty, unique `model_id` |
| `hub_search_defaults` | object | see contracts | `search=""`, `pipeline_tag="text-classification"`, `sort="downloads"`, `limit=5` |

## Entity: AnalysisWarning

| Field | Type | Required | Rules |
|---|---|---|---|
| `code` | `WarningCode` | yes | closed enum |
| `message` | string | yes | user-facing, no secrets, no stack traces |
| `degraded` | boolean | yes | true when the result is not fully trustworthy |

## Entity: ReviewAnalysis (Feature 1 output)

| Field | Type | Required | Rules |
|---|---|---|---|
| `overall_label` | `SentimentLabel` | yes | `MIXED` allowed; `UNKNOWN` when no segment usable |
| `overall_score` | number | yes | aggregated score in `[0,1]`; documented aggregation (D5) |
| `aggregation_method` | string | yes | e.g. `confidence_weighted_with_mixed_rule` |
| `language_status` | `LanguageSupport` | yes | sentiment checkpoint is Vietnamese-only → English = `best_effort` |
| `model_id` | string | yes | FK → ModelDescriptor |
| `segments` | list[`SegmentFinding`] | yes | may be empty only for empty/unknown results |
| `aspects` | list[`AspectFinding`] | yes | ranked by score desc |
| `topics` | list[`TopicFinding`] (optional) | no | populated when the UI also requests topics |
| `warnings` | list[`AnalysisWarning`] | yes | empty list if none |
| `raw_input` | string | yes | original input, truncated only with warning |
| `analyzed_span` | [int,int] | yes | range actually analyzed |
| `elapsed_ms` | number | yes | measured end-to-end |
| `created_at` | datetime | yes | ISO 8601 with +07:00 |

`SegmentFinding`: `text` (exact clause), `start`, `end`, `label` (`PolarityLabel`),
`score`, `low_confidence` (bool).

`AspectFinding`:

| Field | Type | Rules |
|---|---|---|
| `aspect` | `AspectId` | closed enum |
| `display_label` | string | Vietnamese phrase used in UI |
| `label` | `PolarityLabel` | sentiment of the clause |
| `score` | number | sentiment score |
| `aspect_score` | number | zero-shot aspect score |
| `evidence_text` | string | exact substring, `input[start:end]` |
| `start`, `end` | int | offsets; must satisfy substring identity |
| `threshold_used` | number | aspect threshold at analysis time |
| `low_confidence` | boolean | score < settings floor |
| `sentence_index` | int | which segment it came from |

Relationships: `ReviewAnalysis 1—N SegmentFinding 1—N AspectFinding`;
`ReviewAnalysis 1—N TopicFinding` when topics are requested.

## Entity: RequestAnalysis (Feature 2 output)

| Field | Type | Rules |
|---|---|---|
| `intent` | `IntentResult` | required |
| `entities` | list[`EntitySpan`] | may be empty; preserve offsets |
| `slots` | `TravelSlots` | required |
| `missing_slots` | list[string] | subset of slot names |
| `needs_clarification` | list[`ClarificationItem`] | required; empty if none |
| `language_status` | `LanguageSupport` | NER is Vietnamese-only |
| `model_ids` | list[string] | NLI + NER actually used |
| `warnings` | list[`AnalysisWarning`] | required |
| `raw_input` | string | original |
| `analyzed_span` | [int,int] | analyzed range |
| `elapsed_ms` | number | measured |
| `created_at` | datetime | ISO 8601 |

`IntentResult`: `label` (`IntentId`), `display_label` (Vietnamese), `score`,
`candidates` (list of `{label, score, display_label}` ranked), `is_unknown` (bool),
`threshold_used`, `margin_used`.

`EntitySpan`:

| Field | Type | Rules |
|---|---|---|
| `text` | string | exact substring |
| `entity_type` | `EntityType` | mapped from B-/I- labels |
| `raw_label` | string | e.g. `B-LOCATION` before aggregation |
| `score` | number | model score |
| `start`, `end` | int | substring identity invariant |
| `normalized_value` | string \| null | filled only by deterministic parser (locations stay null) |
| `normalization_status` | `SlotStatus` | `extracted` for model spans |

`TravelSlots` (each slot is a `SlotValue`):

| Slot | Type | Rules |
|---|---|---|
| `location` | `SlotValue` | from NER LOC candidate only; `extracted`; never verified venue |
| `start_date` | `SlotValue` | normalized `YYYY-MM-DD` or `needs_clarification` |
| `duration_nights` | `SlotValue` | integer ≥ 1 when normalized |
| `party_size` | `SlotValue` | integer ≥ 1 when normalized |
| `budget` | `SlotValue` | normalized amount + currency (`VND` millions allowed) |

`SlotValue`: `raw_phrase` (string \| null), `normalized_value` (string \| int \| null),
`status` (`SlotStatus`), `source` (`ner` \| `parser` \| `user`), `confidence`
(number \| null). Invariant: `status == normalized` ⇒ `normalized_value != null`;
`status == missing` ⇒ `raw_phrase == null`; `needs_clarification` ⇒ `raw_phrase != null`.

`ClarificationItem`: `slot` (string), `question` (Vietnamese user-facing), `reason`
(`ambiguous_date` \| `missing_slot` \| `low_confidence` \| `unsupported`).

Relationships: `RequestAnalysis 1—1 IntentResult`; `1—N EntitySpan`;
`1—1 TravelSlots` with five `SlotValue`s; user edits produce `source = user`
without re-running inference.

## Entity: TopicAnalysis (Feature 3 output)

| Field | Type | Rules |
|---|---|---|
| `topics` | list[`TopicFinding`] | ranked by score desc; only above threshold unless empty-state flag |
| `threshold_used` | number | echoed from settings |
| `below_threshold` | list[`TopicFinding`] | present for honest empty state / experimentation |
| `language_status` | `LanguageSupport` | multilingual model |
| `model_id` | string | NLI checkpoint |
| `warnings` | list[`AnalysisWarning`] | required |
| `elapsed_ms` | number | measured |

`TopicFinding`: `topic` (`TopicId`), `display_label` (Vietnamese), `score`,
`evidence_text` (exact sentence), `start`, `end`, `threshold_used`, `low_confidence`.

## Entity: HubModelSummary (Model Lab search results)

| Field | Type | Rules |
|---|---|---|
| `model_id` | string | from `HfApi.list_models` |
| `pipeline_tag` | string \| null | Hub value |
| `downloads` | int | Hub value |
| `likes` | int | Hub value |
| `tags` | list[string] | Hub value (subset) |
| `library` | string \| null | Hub value |
| `private` / `gated` | bool/string | never require token for public models |
| `size_mb` | number \| null | from sibling metadata when `full=True`/expand used |
| `search_params` | object | the four filters used, echoed for reproducibility |
| `fixture_data` | boolean | true when shown from fixtures; UI must label `Preview data` |

## Relationships Overview

```mermaid
erDiagram
    AppSettings ||--o{ ModelDescriptor : configures
    ModelDescriptor ||--o| ModelRuntimeState : "runtime state"
    ReviewAnalysis ||--o{ SegmentFinding : contains
    SegmentFinding ||--o{ AspectFinding : yields
    ReviewAnalysis ||--o{ TopicFinding : optional
    RequestAnalysis ||--|| IntentResult : has
    RequestAnalysis ||--o{ EntitySpan : extracts
    RequestAnalysis ||--|| TravelSlots : normalizes
    TravelSlots ||--|| SlotValue : "5 slots"
    RequestAnalysis ||--o{ ClarificationItem : requests
    TopicAnalysis ||--o{ TopicFinding : ranks
    HubModelSummary }o--o{ ModelDescriptor : "candidate for"
```

Every analysis entity aggregates zero or more `AnalysisWarning`; warnings never live
only in logs.

## Validation Rules

1. **Input**: after trimming, `1 <= len(input) <= AppSettings.max_input_chars`;
   violation → `invalid_input` (too short) or truncation + `input_truncated` warning.
2. **Offsets**: entity/aspect/topic evidence MUST satisfy
   `raw_input[start:end] == evidence_text`; a mismatch is a data bug and fails tests,
   it is never silently rendered.
3. **Enum closure**: unknown model labels (e.g. an unexpected `id2label`) raise a
   configuration error → `model_unavailable`; no guessed mapping (research D4).
4. **Thresholds**: `threshold_used` is recorded on every finding so later threshold
   changes remain explainable; changing a setting MUST NOT retroactively relabel an
   existing result in session state until re-analysis.
5. **Intent**: `is_unknown = top_score < intent_min_score OR (top1−top2) < intent_min_margin`.
6. **MIXED**: overall `MIXED` only when both positive and negative evidence survive
   the low-confidence floor; the aggregation inputs are retained.
7. **Slot states**: a slot is never simultaneously `missing` and populated; user-edited
   slots set `source = user` and are not overwritten by a non-submitted rerun.
8. **Model state**: `loaded` requires a successfully constructed pipeline; fixtures
   cannot fabricate `loaded` (a dedicated test asserts this).
9. **Language**: applying the Vietnamese-only sentiment/NER models to non-Vietnamese
   input sets `language_status = best_effort` and adds `language_unsupported` (or
   `best_effort` variant) warning; scores are still shown but marked uncertain.
10. **JSON**: every entity serializes without custom encoders except `datetime` →
    ISO string; tests round-trip all fixtures through `json.dumps`/`loads`.

## State Transitions

### UI state machine (per analysis page)

```text
idle ──submit empty/over-limit──▶ invalid_input ──fix input──▶ idle
idle ──valid submit──▶ loading ──success + high confidence──▶ success
                          │
                          ├──success with any score < floor──▶ low_confidence
                          ├──success with missing slots/fields──▶ partial_result
                          ├──model load/download failure──▶ model_unavailable ──retry──▶ loading
                          └──inference exception──▶ inference_error ──retry/edit──▶ loading
success/low_confidence/partial_result ──edit input or resubmit──▶ loading
success/low_confidence/partial_result ──new page──▶ idle (session state retained per page key)
```

Rules: one submit triggers at most one inference run; `loading` is shown while the
model loads/infers; errors never render partial fabricated results; retry is explicit.

### Model runtime state

```text
not_loaded ──first use──▶ loading ──ok──▶ loaded ──LRU eviction──▶ not_loaded
                              └──failure──▶ error ──explicit retry──▶ loading
```

Invariants: transitions are recorded by the registry only; exactly one state per
model; `loaded_at`/`last_used_at` updated on transitions; eviction calls
`del`+`gc.collect()` before marking `not_loaded`.

### Temporal slot normalization

```text
missing ──parser finds phrase──▶ extracted(raw) ──unambiguous──▶ normalized
                                              └──ambiguous/invalid──▶ needs_clarification
normalized/needs_clarification ──user edits／clarifies──▶ normalized(source=user)
```

Invariant: `raw_phrase` always retained for audit; `normalized` always derived from
`Asia/Ho_Chi_Minh` "today" at analysis time and recorded with the result timestamp.
