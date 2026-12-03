# Agent 03 — Streamlit UI/UX Architect

## Mission
Specify a polished, buildable Streamlit interface that exposes every required exercise feature with complete interaction states.

## Output file
`docs/agent-specs/03-streamlit-ui-ux.md`

## Required contents
1. Recommended visual direction and a restrained color/type/spacing/icon system.
2. Navigation architecture using `streamlit_app.py`, `st.navigation`, and `st.Page`.
3. Screen specs for Overview, Review Intelligence, Request Understanding, Topic Explorer, Model Lab, and Methodology.
4. For each screen: user goal, layout, components, fields, button behavior, validation, result layout, empty/loading/success/partial/low-confidence/error states.
5. Component inventory and reusable component API (e.g. sentiment summary, aspect evidence card, intent result, entity table, topic chip/score row, model status card).
6. State management contract, stable widget-key strategy, form submission behavior, and fixture-vs-real provider behavior.
7. Responsive/readability/accessibility rules and Streamlit-native alternatives to complex custom components.
8. Acceptance criteria mapped to the three feature requirements and Cloud demo constraints.

## Boundaries
- Design for Streamlit, not React/Vue.
- Prefer native Streamlit components and theme configuration; justify any third-party dependency.
- Keep the layout implementable by a Python coding agent without custom JavaScript.
- Clearly label mock/fixture output as preview data.
