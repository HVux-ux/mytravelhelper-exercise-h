# MyTravelHelper implementation tasks

Source of truth: `spec.md`, `plan.md`, contracts, and `docs/mytravelhelper_spec_pack/MASTER_PLAN.md`.

## Runtime and NLP

- [x] Verify pinned dependencies with system `python` and smoke-test all three public checkpoints.
- [x] Implement bounded lazy model loading, real runtime states, and `HfApi.list_models` search.
- [x] Implement review sentiment and aspect evidence, request intent/NER/slots, and review topics using the result contracts.
- [x] Confirm evidence offsets, uncertain results, and safe model failure states.

## UI and evidence

- [x] Make real inference the final UI default, connect Model Lab, and review responsive layout.
- [x] Run pure logic and UI tests plus real-model flows; record measured limitations.
- [x] Execute Exercise H notebook with actual outputs, screenshot, setup, and source links.

## Submission

- [x] Inspect and copy the existing Exercise A PDF without modifying its original.
- [x] Verify installation through system `python` and exclude caches/secrets from Git.
- [ ] Deploy to free Streamlit Community Cloud, test its three flows, and record the live URL in the notebook.
