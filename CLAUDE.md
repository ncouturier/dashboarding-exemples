# dashboarding-exemples

Three parallel implementations of the same ML-classifier dashboard — `dash/`,
`shiny/`, `streamlit/` — each a standalone Python app (`pyproject.toml`, `tests/`,
Docker setup) sharing the same module layout: `app.py`, `classifiers.py`,
`datasets.py`, `visualizations.py`.

## Agent skills

### Issue tracker

Issues live as markdown files under `.scratch/<feature-slug>/` in this repo.
See `docs/agents/issue-tracker.md`.

### Triage labels

The five canonical roles, used verbatim as label strings.
See `docs/agents/triage-labels.md`.

### Domain docs

Single-context — one `CONTEXT.md` + `docs/adr/` at the repo root.
See `docs/agents/domain.md`.
