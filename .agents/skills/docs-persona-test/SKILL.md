---
name: docs-persona-test
description: Use when asked to run, re-run or extend the documentation persona test, grade the docs against reader questions, or update docs-review/control-checklist.md after documentation changes.
---

# Docs persona test

## Overview

Grade the docs by trying to answer real reader questions the way that reader navigates. The grade must depend only on the docs, so two runs on the same commit give the same result.

Files:

- `docs-review/control-checklist.md`: questions, grades, scorecard, contradictions.
- `docs-review/persona-test-report.md`: method, findings, backlog.
- `.codemap/DOCMAP.md`: generated map of the docs (sidebar, click depth per persona, links, metadata, version facts). Built by `scripts/docmap.py` in this skill. Never commit or edit it.

## Run

1. Record the run: `git rev-parse --short HEAD` and `git branch --show-current`.
2. Build the docs map: `python3 .agents/skills/docs-persona-test/scripts/docmap.py . --if-stale`. Check that the header `head=` matches the commit from step 1. For the AI agent persona, also run `npm run build`, so `build/llms.txt` exists.
3. Pick personas: the ones the user named, else all in the checklist.
4. For two or more personas, dispatch one read-only reviewer per persona, in parallel, with the reviewer brief below. For one persona, follow the brief yourself.
5. Merge the results into `control-checklist.md` (see Output).
6. Recount the scorecard from the question tables. Never edit totals by hand.
7. Tell the user: scores before and after, every grade change with its reason, new contradictions.

Do not edit anything under `docs/` during a run. Testing and fixing are separate steps.

## Grading rubric

Apply the first row that matches, top to bottom.

| Grade | Rule |
|---|---|
| ❌ | No page answers it, including search |
| 🔀 | Two pages give conflicting answers, **or** the answer is only in another persona's start section, **or** a page needed first comes later in the sidebar |
| 🟡 | The answer is partial, **or** only in release notes, **or** needs 3+ hops from the start section's landing page, **or** only findable with search |
| ✅ | A complete answer on a page reachable from the start section's landing page in 2 hops or fewer |

A hop is one click from the start section's landing page: a category card or a sidebar item. Following a link inside a page is also one hop.

Release notes are `docs/new-features/`, `docs/release-changelogs/` and `docs/migration-notes/`. They are shared by all personas. An answer found only there is 🟡 ("only in release notes"), not 🔀 ("another persona's start section").

A question's grade changes only when the docs changed or the rubric row applies differently. A different opinion is not a reason.

Clarifications, from comparing two runs on the same commit:

1. "Only in another persona's start section" applies only when the persona's own start section has nothing on the topic. If the own section has part of the answer, grade 🟡.
2. A page that says it is outdated, for example "applies to versions before 9", does not conflict with newer pages. Grade 🟡 when the current answer is only elsewhere. Two pages that state different facts without such a label are 🔀.
3. A partial answer has at least one step or fact that answers the question as asked. A definition does not answer "How do I...", and code that uses a framework does not answer "What is it?". Without such a step or fact, grade ❌.

## Reviewer brief

Each reviewer receives: the path to `.codemap/DOCMAP.md`, the persona row (start section, goal), the question ids and texts only (copied into the brief, without grades or evidence), the rubric above, and these steps. Reviewers do not open `control-checklist.md`, so earlier grades cannot steer them:

1. Read `.codemap/DOCMAP.md` first. It gives the sidebar order, how many clicks each page is from the persona's start, which pages link to each other, and every line that states a version. Use it for hop counts and to choose which pages to open. Do not re-read the whole section to rebuild the navigation. If the map and a page disagree, trust the page and report the difference.
2. Open the start section's landing page, then the pages the map and the questions point to. The AI agent starts at `/llms.txt`, which the build generates (`docusaurus-plugin-llms` in `docusaurus.config.js`).
3. For each question, find the answer, then apply the rubric.
4. Grep `docs/` as the search fallback.
5. Return one row per question: `id | grade | rubric row used | file path(s) | blocker (quote, one line)`.
6. Return a separate list of problems seen that no question covers.
7. Return new questions only under "Proposed questions". Never replace existing ones.

## Output

In `control-checklist.md`:

- Update each persona table (grade and "Where the answer is today").
- Set "Last run" to `date (commit)` for each tested persona.
- Append to `## Run log`: date, commit, personas, and one line per grade change: `S2 ❌ → 🔀: rubric row "conflicting answers" (install/docker.md vs downloading-installer.md)`.
- Add conflicts to `## Known contradictions`.
- Add unscored problems to `## Other findings`.
- Add proposed questions under `## Proposed questions`. The user decides whether they join the test.

## Common mistakes

| Mistake | Fix |
|---|---|
| Changing a grade because it "seems fairer" | Only a docs change or a different rubric row changes a grade |
| Grading by search hits alone | Navigate from the start section first. Search only lowers a grade to 🟡 |
| Fixing docs during the run | Report the problem. Fix it in a separate step |
| Reporting findings only in chat | Write them to the checklist sections above |
| Letting reviewers read the checklist | Copy only the question texts into the brief. A reviewer that sees earlier grades tends to repeat them |
| Counting hops by hand when the map gives them | Take click depth from `.codemap/DOCMAP.md`. Count by hand only for the home page, which the map does not cover |
| Comparing scores across rubric versions | After a rubric change, re-run every persona before comparing totals |
