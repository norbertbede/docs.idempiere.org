---
name: docs-personas
description: Use when working on the documentation from the reader's side. Running, re-running or extending the persona test, grading the docs against reader questions, reorganising or restructuring the docs, adding a section or start page for a reader group (consultant, sysadmin, developer, integrator, evaluator, AI agent), moving or renaming docs pages or folders, or changing the sidebar structure.
---

# Docs personas

Seven simulated readers ask 90 questions of the docs. The share they can answer shows whether a change helped.

## Choose the task

| Task | Read first |
|---|---|
| Test or grade the docs, or update grades after a change | [references/run-test.md](./references/run-test.md) |
| Reorganise, add a section or start page, move or rename pages | [references/reorganise.md](./references/reorganise.md) |

Read the whole file for your task before you start. Testing and changing the docs are separate steps: do not edit `docs/` during a test.

## Personas

| Persona | Start page | State |
|---|---|---|
| Evaluator | `docs/introduction.md` | Exists, extend |
| Consultant or end user | `docs/basic-functional/introduction.md` | Exists, extend |
| Sysadmin | `docs/basic-installation/introduction.md` | Exists, extend |
| Plugin developer | `docs/basic-development/introduction.md` | Exists, extend |
| Integrator | `docs/integrate/index.md`, sidebar position 42 | Add |
| Frontend developer | `docs/integrate/choose-your-ui-approach.md`: a separate app over REST, or the built-in ZK UI (links to Basic development, and to `docs/web-ui/` where that section exists) | Add |
| AI agent | `/llms.txt`, built from `docusaurus.config.js` | Extend |

Until a page marked "Add" exists, the test starts at the section named in the "Starts at" line of the checklist.

## Reference data

| File | Contains |
|---|---|
| [question-checklist.md](./references/question-checklist.md) | Questions, current grades, scorecard, contradictions, run log. The test updates it |
| [direction.md](./references/direction.md) | Target structure and page types. A proposal, not yet adopted by the maintainers |
| [facts-sheet.md](./references/facts-sheet.md) | Facts that pages state differently, for a maintainer to confirm |
| [archive/](./references/archive/) | Reports of earlier runs, including the [action plan](./references/archive/2026-11/persona-review.md#action-plan) |
| `scripts/docmap.py` | Builds the docs map that the test uses |
