# Documentation review: persona test report

> Archived. Results and method as of 2026-11-19. Current grades: [question-checklist.md](../../question-checklist.md). Current rubric: [run-test.md](../../run-test.md#grading-rubric). File and skill names below are from that time.

This report explains why we review the documentation with personas, how the test works, and what it found on `main`.

The reusable question list and the grades are in [question-checklist.md](../../question-checklist.md).

## Contents

1. [Why we review the docs](#why-we-review-the-docs)
2. [Method](#method)
3. [Results](#results)
4. [How to re-run the test](#how-to-re-run-the-test)

## Why we review the docs

Most of the site was moved from the old wiki (wiki.idempiere.org) page by page. The content is valuable, but it reads like a set of wiki pages rather than documentation for someone who wants to learn and use iDempiere.

A first review in September 2026, of the 491 pages at that time, found:

- **The site was organized by release, not by task.** 406 pages, about 65% of all text, were "New features" articles sorted by version. A consultant looking for how accounting works had to know which release introduced it.
- **Page metadata was wiki leftovers.** 352 of 461 page descriptions were lines such as `**Developer:** Carlos Ruiz`. Search results, link previews and AI tools had no summary of what a page covers.
- **Pages opened with filing labels.** 381 pages started with `**Goal:** Functional` or similar, not with what the feature does.
- **Many pages were very short.** 228 pages had fewer than 150 words. The median page had 164 words.
- **The same topic lived in several places.** There were three "Purpose" introductions, four pages on how to contribute, and four different 2Pack file naming rules.
- **The core concepts were never explained.** No page explained the Application Dictionary, even though every developer page depends on it.

We compared the site with documentation that works well for mixed audiences: React, Angular, Next.js and Vercel, Stripe, the Diátaxis framework, and ERP projects Odoo, metasfresh, ERPNext, Tryton and Microsoft Business Central. They share a few patterns:

- Separate top-level sections for each audience: users, administrators, developers, integrators.
- One early page that explains the mental model of the product.
- Evergreen how-to pages, with release notes kept separate.
- Integration and API documentation as a named section of its own.
- A real one-line summary on every page, and a machine-readable index for AI tools.

## Method

We tested the documentation the way readers use it: by trying to answer real questions.

### Personas

| Persona | Starts at | Goal |
|---|---|---|
| Consultant or end user | Basic functional | Set up and demo iDempiere for a small distribution company |
| Sysadmin | Basic installation | Install for a customer, run it in production, upgrade from 12 to 14 |
| Plugin developer | Basic development | Customize iDempiere with plugins, without changing core |
| Integrator | Basic development (the site has no integration section) | Sync an e-shop and other systems with iDempiere data |
| Frontend developer | Basic development | Build a custom web or mobile UI, and change the look of the built-in web UI |
| Evaluator | Home page, then About the iDempiere documentation | Decide in 30 minutes whether iDempiere fits |
| AI agent | `/llms.txt`, then any page and its metadata | Get precise, current facts to help a developer |

### Steps

1. **Write the questions.** For each persona, we wrote the 6 to 15 questions a real person asks first, based on the common "top tasks" for that kind of documentation. For example, a sysadmin first asks about system requirements, the current stable version and backups.
2. **Answer from the docs only.** For each question, we navigated like that reader: the sidebar section for their role, then its landing page, then the sidebar. Search was used only as a fallback. We noted when the only answer was in release notes or in another audience's section.
3. **Grade each answer.** Apply the first row that matches, top to bottom:

   | Grade | Rule |
   |---|---|
   | ❌ | No page answers it, including search |
   | 🔀 | Two pages give conflicting answers, or the answer is only in another persona's start section, or a page needed first comes later in the sidebar |
   | 🟡 | The answer is partial, or only in release notes, or needs 3 or more hops from the start section's landing page, or only findable with search |
   | ✅ | A complete answer on a page reachable from the start section's landing page in 2 hops or fewer |

   A grade changes only when the docs change or a different rubric row applies, never because of a different opinion.

4. **Record evidence.** For each question we recorded the file where the answer is, what blocked the reader, and a suggested fix.
5. **Check facts across pages.** We listed facts that pages state differently, such as the current stable version.

### Limits of this test

- The personas were simulated by AI reviewers, not observed with real users. The questions and grades should be checked by community members in each role.
- Search was simulated by searching the source files, not with the site's search box.
- The questions were first run on the `refactor/docs-ia` branch, which split the docs into one tab per audience. That structure was not adopted, so its scores are not comparable with runs on `main`.
- External documentation, such as the REST API docs, was only checked where our pages link to it.
- The questions were written from best-practice "top tasks", not from real community questions. Questions asked in the forums, the mailing list and Mattermost were ingested into the CloudEmpiere knowledge hub, but that source was not available during this review. The production hub holds only Application Dictionary metadata.

## Results

First run on `main`, 2026-11-19, at `d5b1abc7f`. This is the baseline for later runs.

| Persona | Questions | ✅ | 🟡 | ❌ | 🔀 |
|---|---|---|---|---|---|
| Consultant or end user | 15 | 3 | 8 | 2 | 2 |
| Sysadmin | 15 | 2 | 8 | 1 | 4 |
| Plugin developer | 15 | 4 | 5 | 3 | 3 |
| Integrator | 12 | 0 | 6 | 5 | 1 |
| Frontend developer | 15 | 3 | 7 | 5 | 0 |
| Evaluator | 12 | 1 | 4 | 1 | 6 |
| AI agent | 6 | 3 | 2 | 0 | 1 |
| **Total** | **90** | **16** | **40** | **17** | **17** |

16 of 90 questions, 18%, get a complete answer where the reader looks first.

The grades per question, 17 contradictions, other findings and proposed questions are in [question-checklist.md](../../question-checklist.md).

## How to re-run the test

### With an AI agent

The repository includes an agent skill, `docs-persona-test`, in `.agents/skills/docs-persona-test/SKILL.md`. Ask the agent, for example:

- "Run the docs persona test."
- "Re-run the persona test for Sysadmin and Integrator."

The skill:

1. Records the commit and branch.
2. Runs one reviewer per persona in parallel.
3. Grades every question with the rubric above.
4. Updates [question-checklist.md](../../question-checklist.md): grades, "Last run", the run log with a reason for every grade change, contradictions, other findings and proposed questions.
5. Recounts the scorecard from the question tables.

It never edits `docs/` during a run. Testing and fixing are separate steps.

The skill was tested before it was adopted. Without it, an agent changed a grade as a "judgment call", did not record the commit, and reported findings only in chat. With it, the agent applied the rubric, logged each change with its reason, and caught a counting error in the scorecard.

### By hand

1. Open [question-checklist.md](../../question-checklist.md).
2. For each persona, start at the section listed and try to answer every question from the site.
3. Grade each answer with the rubric. Update "Where the answer is today".
4. Recount the scorecard, and add a line to the run log for every grade change.
5. Add new questions under "Proposed questions".

### Validate the questions with community data

When the knowledge hub with the ingested forum, mailing list and Mattermost questions is available again:

1. Pull the most-asked questions for each persona.
2. Compare them with the checklist. Add frequent questions that are missing under "Proposed questions", with how often they were asked.
3. For each ❌ or 🟡 question, look for a community answer and record the thread as a source for the page that fixes it. Mark facts taken from threads with `TODO: verify` until a maintainer confirms them.

The Application Dictionary metadata in the hub is already usable. Window, field and process help texts can be a source for functional reference pages.

Run the test after each group of documentation changes. The goal is for every question to reach ✅.
