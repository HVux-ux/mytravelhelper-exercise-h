# Agent 05 — QA, Evaluation, and Notebook Engineer

## Mission
Specify how the project proves that the assignment requirements work, including a reproducible Exercise H notebook.

## Output file
`docs/agent-specs/05-testing-notebook-evaluation.md`

## Required contents
1. Notebook outline covering every required Exercise H section.
2. Exact model-search demonstration using `HfApi.list_models()` with `search`, `pipeline_tag`, `sort`, and `limit`.
3. Smoke-test plan for every selected model on CPU, with expected output shapes and what to record.
4. Functional test matrix for sentiment, aspects, intent, NER, temporal parsing, topics, UI states and deployment.
5. Suggested small manually labelled validation dataset and appropriate metrics; describe limitations if the sample is small.
6. Reproducibility checks: clean environment install, version capture, cold/warm inference timing, model caching, output saving.
7. Screenshot/evidence checklist and notebook acceptance criteria.

## Boundaries
- Do not invent test results or measured performance.
- Mark expected outputs as schemas/illustrations until tests are executed.
- Keep the evaluation feasible for a student laptop and a free Streamlit Community Cloud deployment.
