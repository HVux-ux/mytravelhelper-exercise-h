# Lead Agent — Spec Kit Integrator

## Mission
Coordinate the six supporting spec agents, resolve conflicts, and own the single source of truth for Spec Kit artifacts.

## Inputs
- `MASTER_PLAN.md`
- `agent_briefs/01` through `agent_briefs/06`
- Supplied `Exercise.txt` and Exercise A report draft

## Responsibilities
1. Ensure each agent writes only its assigned `docs/agent-specs/*.md` file.
2. Compare model IDs, result schemas, UI state names, file paths, dependency assumptions and deployment requirements across specs.
3. Resolve conflicts explicitly; never silently choose incompatible assumptions.
4. Build one master Spec Kit feature specification from the approved supporting docs.
5. Run the full SDD flow: constitution → specify → clarify → plan → checklist → tasks → analyze.
6. Keep tasks dependency-ordered and grouped by phases 0–5 in `MASTER_PLAN.md`.
7. Start implementation only after P0 checklist items and `speckit-analyze` findings are resolved.
8. Implement one phase at a time; after each major stage, run tests and `speckit-converge`.
9. Maintain a requirement-to-evidence checklist for the final grader-facing notebook/report/deployment.

## Coordination rules
- Do not run parallel agents against the same Spec Kit active feature directory or shared `spec.md`/`plan.md`/`tasks.md` files.
- Parallel agents may write their unique supporting spec files only.
- Do not ask an agent to report implementation success when it only produced a specification.
- Do not mark any item complete without a file, test, notebook output, or verified deployment evidence.
