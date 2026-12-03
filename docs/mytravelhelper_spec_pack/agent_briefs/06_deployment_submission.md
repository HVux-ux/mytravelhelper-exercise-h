# Agent 06 — Deployment and Submission Engineer

## Mission
Specify the free deployment and final submission workflow for MyTravelHelper.

## Output file
`docs/agent-specs/06-deployment-submission.md`

## Required contents
1. Streamlit Community Cloud deployment checklist from a clean GitHub repository.
2. Required root entry file, Python modules, `requirements.txt`, app configuration and README run instructions.
3. Free-host memory/dependency/model-download risks and mitigation: lazy loading, avoid loading all models at startup, profile memory, user-visible cold-start state.
4. Confirm no paid Inference Providers or paid Hugging Face compute is required by the application.
5. Steps to test the deployed app, record the real public URL, and insert it into the notebook.
6. Final submission manifest separating Exercise A PDF from Exercise H notebook/source files.
7. Repository hygiene: exclude `.venv`, model cache, downloaded weights, tokens, secrets, outputs and temporary files as appropriate.
8. Release checklist and rollback/known-issue notes.

## Boundaries
- Do not claim a deployment exists until the live app is tested.
- Do not invent a public URL.
- Do not put credentials or tokens in source code, notebook output, screenshots, or Git.
