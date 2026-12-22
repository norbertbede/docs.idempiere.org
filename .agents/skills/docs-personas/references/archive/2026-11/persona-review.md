# Persona review of docs.idempiere.org, November 2026

> Archived. Results and method as of 2026-11-19. Current grades: [question-checklist.md](../../question-checklist.md). Current rubric: [run-test.md](../../run-test.md#grading-rubric). File and skill names below are from that time.

This document explains how we measure the iDempiere documentation, how the score is counted, what the first measurement on `main` found, and what we plan to do about it.

- Measured on: 2026-11-19, `main` at `d5b1abc7f`
- Question list and grades per question: [question-checklist.md](../../question-checklist.md)
- Agent skill that runs the test: `.agents/skills/docs-persona-test/SKILL.md`

## Summary

16 of 90 reader questions, 18%, get a complete answer where the reader looks first.

| ✅ Answered | 🟡 Partial or hard to find | ❌ Not answered | 🔀 Conflicting or in the wrong place |
|---|---|---|---|
| 16 | 40 | 17 | 17 |

Three problems cause most of the gap:

1. **Pages disagree on basic facts.** The current stable version is 12 on some pages and 13 on others. The minimum PostgreSQL version is 10, 11, 13 or 14. These two conflicts make 7 questions 🔀. Conflicts on the update command and the plugin entity type make 2 more.
2. **Some readers have no place to start.** There is no section for integrators or frontend developers, and the introduction gives an evaluator almost no facts.
3. **Core concepts and everyday tasks are missing.** No page explains the Application Dictionary or document actions, and there are no pages for entering a Sales Order or creating a Product.

## Methodology

### Idea

We test the documentation the way readers use it. A reader arrives with a question, starts in the part of the site meant for them, and clicks until they find an answer or give up. If the answer is missing, contradicted or hidden, the reader fails, even when the content exists somewhere on the site.

### Personas

| Persona | Starts at | Goal | Questions |
|---|---|---|---|
| Consultant or end user | Basic functional | Set up and demo iDempiere for a small distribution company | 15 |
| Sysadmin | Basic installation | Install for a customer, run it in production, upgrade from 12 to 14 | 15 |
| Plugin developer | Basic development | Customize iDempiere with plugins, without changing core | 15 |
| Integrator | Basic development (no integration section exists) | Sync an e-shop and other systems with iDempiere data | 12 |
| Frontend developer | Basic development | Build a custom web or mobile UI, and change the look of the built-in web UI | 15 |
| Evaluator | Home page, then About the iDempiere documentation | Decide in 30 minutes whether iDempiere fits | 12 |
| AI agent | `/llms.txt`, then any page and its metadata | Get precise, current facts to help a developer | 6 |

The questions are the ones a person in that role asks first, based on common "top tasks" for product documentation. Examples: "What is the minimum PostgreSQL version?" (Sysadmin), "How do I enter a Sales Order and complete it?" (Consultant), "Is there a TypeScript client for the REST API?" (Frontend developer).

### Steps

1. **Start where the reader starts.** Open the persona's sidebar section and read its landing page.
2. **Navigate, then search.** Follow the sidebar and the links inside pages. Search the source files only when navigation fails.
3. **Grade each question** with the rubric below.
4. **Record evidence:** the file that answers it, and a one-line quote of what blocks the reader.
5. **Collect contradictions:** facts that two pages state differently.
6. **Collect other findings:** problems that no question covers, such as broken references or outdated pages.

One AI reviewer per persona runs these steps in parallel. The reviewers only read. Testing and fixing are separate steps.

### Limits

- The personas are simulated by AI reviewers, not observed with real users. Community members in each role should check the questions and the grades.
- Search is simulated by searching the source files, not with the site's search box.
- External documentation, such as the REST API docs, counts only where our pages link to it, and only for what the link promises.
- The questions come from best-practice top tasks, not yet from real community questions. Checking them against forum, mailing list and Mattermost questions is still to do.

## How we count

### Grades

Apply the first row that matches, top to bottom. The order matters: a conflicting answer is 🔀 even if it is also partial.

| Grade | Rule |
|---|---|
| ❌ | No page answers it, including search |
| 🔀 | Two pages give conflicting answers, or the answer is only in another persona's start section, or a page needed first comes later in the sidebar |
| 🟡 | The answer is partial, or only in release notes, or needs 3 or more hops from the start section's landing page, or only findable with search |
| ✅ | A complete answer on a page reachable from the start section's landing page in 2 hops or fewer |

### Definitions

- **Hop:** one click from the start section's landing page: a category card, a sidebar item, or a link inside a page.
- **Release notes:** `docs/new-features/`, `docs/release-changelogs/` and `docs/migration-notes/`. They belong to all personas. An answer found only there is 🟡, not 🔀.
- **Another persona's start section:** for example, a Sysadmin answer that exists only in Basic functional. The reader would not look there.

### Clarifications

Two runs on the same commit disagreed on 8 of 90 questions. Three rules settle those cases:

1. "Only in another persona's start section" applies only when the persona's own start section has nothing on the topic. If the own section has part of the answer, grade 🟡.
2. A page that says it is outdated, for example "applies to versions before 9", does not conflict with newer pages. Grade 🟡 when the current answer is only elsewhere. Two pages that state different facts without such a label are 🔀.
3. A partial answer has at least one step or fact that answers the question as asked. A definition does not answer "How do I...", and code that uses a framework does not answer "What is it?". Without such a step or fact, grade ❌.

### Rules that keep the score honest

1. **A grade changes only for a reason.** Either the docs changed, or a different rubric row applies. A different opinion is not a reason.
2. **Every change is logged** in the run log of the checklist, with the rubric row and the files involved.
3. **Totals are recounted from the question tables**, never edited by hand. In this run, one reviewer reported 3 ✅ in its summary but graded 4 ✅ in its rows. The rows count.
4. **Only compare runs that use the same rubric and start points.** An earlier run on the `refactor/docs-ia` branch used one navbar tab per audience. That structure was not adopted, so its totals (13 ✅, 44 🟡, 16 ❌, 17 🔀) are not comparable with this baseline.
5. **The score is a count of questions**, not a percentage of pages. A large site can have many good pages and still fail the questions readers ask first.

## Results

### Scorecard

Each row is one persona. "Questions" is how many reader questions that persona has. The other four columns count those questions by grade, so each row adds up to its number of questions.

| Column | Meaning | What the reader experiences |
|---|---|---|
| ✅ Answered | A complete answer, at most 2 clicks from where the reader starts | Finds the answer quickly |
| 🟡 Partial or hard to find | Part of the answer, or only in release notes, or 3 or more clicks away, or only through search | Finds something, but not enough, or only by luck |
| ❌ Not answered | No page answers it | Gives up, or asks in the forum |
| 🔀 Conflicting or in the wrong place | Two pages disagree, or the answer is only in another persona's section, or a page needed first comes later | Gets a wrong or uncertain answer, or never looks in the right section |

How to read a row, for example the Sysadmin: of 15 questions, 2 are answered, 8 are partial, 1 is not answered and 4 run into conflicting pages.

The score that matters most is ✅. The goal is that every question reaches ✅. 🔀 is the most harmful grade, because the reader may act on a wrong answer without knowing it. "How we count" above gives the exact rules.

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

What the totals say:

- **16 of 90 (18%) are answered.** Most readers do not find a complete answer where they look first.
- **40 are partial.** The content often exists, but in release notes, in fragments, or deeper than readers look. These are the cheapest to improve, because the facts are already written.
- **17 have no answer.** These need new pages, written by people who know the topic.
- **17 run into conflicts or the wrong section.** 9 of them come from pages that disagree on facts such as the stable version. A maintainer can settle those quickly. See [facts-sheet.md](../../facts-sheet.md).
- **By persona:** the integrator has no answered question and no section of its own. The evaluator has 6 of 12 questions in conflict or in the wrong place, mostly because the introduction states few facts. Developers and the AI agent do best, because the plug-in tutorials and `llms.txt` are complete.

### Consistency check

We ran the test twice on the same commit. The second run gave each reviewer a generated map of the docs (`.codemap/DOCMAP.md`, see [How to re-measure](#how-to-re-measure)).

- 82 of 90 grades matched. For the three reviewers that graded without seeing the first run's grades, 35 of 42 matched.
- One difference was an error in the first run: the release cadence (E9) is in the v13 changelog.
- Six differences came from unclear rubric wording. The three clarifications under [How we count](#how-we-count) settle them. Two grades changed in total: E9 and F9, both from 🔀 to 🟡.
- With the map, the slowest reviewer took 80 seconds instead of 142, with 32% fewer tool calls.

### Findings by persona

**Consultant or end user.** Vocabulary, Business Partners and login are well covered. The flows a demo needs have no pages: entering a Sales Order, creating a Product and a Price List, receiving and shipping goods. Document actions such as Complete, Void and Reverse are listed as codes but never explained. Getting Started refers to an "Info Window section below" that does not exist.

**Sysadmin.** Docker and running the server as a service work. Pages disagree on the minimum PostgreSQL version, the stable version, the update command and the default users. The installation introduction promises production instructions in "a future chapter". There is nothing on log locations, backups with restore, or monitoring.

**Plugin developer.** The tutorials for model generation, document events, processes and forms are complete. No page defines the Application Dictionary. There is nothing on tests, Javadoc or debugging. Pages disagree on the entity type for plugin records and on 2Pack file names. The build page comes after the page that installs the built plugin.

**Integrator.** No question is fully answered. The site has no integration section, and REST is mentioned in passing on about 8 pages. Three pages link three different places as the REST documentation. Nothing covers queries, creating documents, running processes, CORS or a TypeScript client.

**Frontend developer.** For the built-in ZK web UI, the form, dashboard panel and field editor tutorials work. ZK itself is never introduced, and the themes page describes the approach from before iDempiere 9. For a separate app over REST, the same gaps as for the integrator apply.

**Evaluator.** Only "What is iDempiere?" is fully answered. The release cadence is only in the v13 changelog. The license, modules, tech stack and support policy exist only in other sections, which an evaluator does not visit. The introduction labels the demo server "12 Kudos Stable", while the developer introduction labels the same URL "13 Orion Stable". The home page cards have no links.

**AI agent.** `llms.txt` exists and covers every page that is not excluded, and the callout versus event handler question is answered clearly. But `llms.txt` is one flat list, 68% of it is release notes, about 70 entries have the description "a New Feature in iDempiere N", and nothing on the site links to it.

### Contradictions

The checklist lists 17. These five cause the most failed questions:

| Fact | What the pages say |
|---|---|
| Current stable version | 12 in `introduction.md` and `docker.md` (`12-release`), 13 in `downloading-installer.md` and `basic-development/introduction.md` |
| Is v14 released? | "Features integrated in iDempiere v14" in `new-features/v14/`, "has not been released yet" in `migration-notes/v14/technical-notes.md` |
| Minimum PostgreSQL | 14 in `install-prerequisites.md`, 11 in `docker.md`, 10 in `installing-from-installers.md`, 13 in `migration-notes/v13/technical-notes.md` |
| Update command | `./update.sh` with no arguments in `idempiere-upgrade-guide.md`, a `job/iDempiere11` URL labelled "for 12" plus extra steps in `post-installation.md` |
| Default users | 5 users without passwords in `post-installation.md`, 2 users in `basic-functional/login.md` |

## Why not reorganise first

A new structure for the whole site is an obvious idea: one section per audience, as many product sites do. We tested that idea before, and the measurements on `main` show it would fix few questions now.

### Why the 74 open questions fail

Each question that is not ✅ fails for one main reason:

| Cause | Questions | Fixed by |
|---|---|---|
| Two pages state different facts | 9 (🔀) | Settling the facts (Phase 1) |
| The answer is in another persona's section, or a page needed first comes later in the sidebar | 8 (🔀) | Structure (Phases 2 and 3) |
| No page answers it | 17 (❌) | New content (Phases 4 and 6) |
| The answer is only or mostly in release notes | 17 (🟡) | Evergreen pages in the reader's section (Phase 5) |
| The answer is partial | 23 (🟡) | Completing existing pages (Phases 2 to 6) |
| **Total** | **74** | |

Moving pages to new sections addresses the second row: 8 of 74 questions.

### What the evidence shows

1. **A structure split by audience did not change the result.** In October 2026, the `refactor/docs-ia` branch split the docs into six audience tabs. It scored 13 ✅, 44 🟡, 16 ❌, 17 🔀. `main` today, without the split, scores 16 ✅, 40 🟡, 17 ❌, 17 🔀. The start points differ, so the totals are not strictly comparable, but the same questions failed in both structures, for the same reasons.
2. **Navigation inside each section works.** The docs map counts clicks from each persona's start. The consultant reaches all 6 pages of Basic functional within 2 clicks, and developers reach 43 of the 45 pages of Basic development. Readers do not fail because pages are hard to reach. They fail because the answer is missing, partial or contradicted.
3. **Moving pages is expensive while work is in progress.** Several documentation branches are open at any time, and new pages go into the current folders. A large move conflicts with all of them. When the `refactor/docs-ia` branch was synced with `main` in October, every new upstream page had to be placed by hand and 22 links fixed.

### What we change in the structure now

Only changes that add, without moving existing pages:

1. An integration section (Phase 3). The integrator has no starting point today, and no question is fully answered.
2. A better front door (Phase 2): facts on the introduction, linked home page cards and a fixed sidebar order.
3. Evergreen pages in each reader's section (Phase 5). The release notes stay and link to them.

### When to reconsider

Reconsider a reorganisation after Phases 1, 2 and 5, if the next persona run shows that "the answer is in another persona's section" has become the main reason questions fail. The run log and the docs map give the numbers for that decision.

## Action plan

### How the plan is built

Each of the 74 questions that are not ✅ is assigned to exactly one phase, the phase whose work can fix it. A phase's question count is therefore the most it can improve the score. The phases are ordered by how many questions they can move per unit of work, and by what they need from other people:

- **Confirm:** a maintainer confirms a fact. Small effort, but blocks the rest.
- **Reorganize:** move, link or reorder existing content. No new facts.
- **Rewrite:** change existing text. Needs maintainer approval.
- **Author:** new content that needs someone with expert knowledge.

The repository rules apply to every phase: no content change without approval, and facts we cannot confirm are marked `<!-- TODO: verify -->`. Each phase ends with a persona re-run, so we measure the change instead of guessing it.

### Overview

| Phase | Work | Type | Questions it can move |
|---|---|---|---|
| 1 | Settle the conflicting facts | Confirm, Rewrite | 11 |
| 2 | Front door, navigation and metadata | Reorganize, Rewrite | 9 |
| 3 | Integration section | Reorganize, Author | 19 |
| 4 | Core concepts | Author | 6 |
| 5 | How-to content out of release notes | Rewrite | 10 |
| 6 | New content for missing tasks | Author | 19 |
| | **Total** | | **74** |

### Phase 1: settle the conflicting facts

**Goal:** every page states the same version facts, taken from one source.

1. Draft a facts sheet with every value the pages state differently, and its sources:
   - the current stable version, the development version and the v14 status;
   - Java and the minimum and recommended PostgreSQL version per version line;
   - the Docker image tag for the stable version;
   - the `update.sh` command and its steps (sign, SyncDB);
   - the default users and where their passwords are documented;
   - the maintenance and release policy;
   - the entity type and 2Pack file name to use in plugins.
2. A maintainer confirms each value.
3. Keep the facts in one place. The Compare versions page and `platform-requirements/*.yml` already hold version data, so extend them rather than adding a new page. Other pages link there instead of repeating the facts.
4. Fix the demo server labels in `introduction.md` and `basic-development/introduction.md`.

**Questions:** C1, C14, S1, S2, S8, S12, D11, E8, E9, E12, A1.

### Phase 2: front door, navigation and metadata

**Goal:** each persona can reach what already exists, and the evaluator finds the key facts on the introduction.

1. Add short facts to `introduction.md`, each linking to the detailed page: license, modules, tech stack, release policy (E4, E5, E7, E9 facts from Phase 1, E10).
2. Link the home page cards, or remove the "Configuration" and "Production" cards that have no section.
3. Fix the sidebar order:
   - duplicate `sidebar_position` values in Basic installation and Basic development;
   - `creating-windows.md`, which has no position;
   - the build page placed after the install page (D12).
4. Link the development environment setup from `developing-plugins.md` (D3).
5. Fix dangling references:
   - "See Info Window section below" in `getting-started.md` (C10);
   - the garbled report example in `getting-started.md` (C11);
   - the event annotation links in `plugin-eventhandler.md`.
6. Replace the about 70 boilerplate descriptions with real one-line summaries (A5).
7. Make `llms.txt` findable: link it from the site and from `robots.txt`.
8. Add a check to the lint workflow for duplicate `sidebar_position` values, so the problem does not come back.

**Questions:** C10, C11, D3, D12, E4, E5, E7, E10, A5.

### Phase 3: integration section

**Goal:** integrators and frontend developers have a place to start.

**Part A, Reorganize (no new facts):**

1. Add an "Integrate with iDempiere" section with an overview: REST for client apps, SOAP as a plugin since v14, event handlers for server-side reactions.
2. Name one canonical REST documentation site and link it everywhere. Today three pages link three different targets.
3. Collect what exists on installing REST, authentication and API roles, and link the Docker and installation pages.
4. Add a "Choose your UI approach" page: a separate app over REST, or customizing the built-in ZK UI.

**Part B, Author (with the REST plugin maintainers):** queries and paging, creating documents and running document actions, running processes and reports, webhooks, CORS, OpenAPI and TypeScript clients, window metadata over REST.

**Questions:** Part A: I1, I2, I3, I4, I11, F1, F2, F3, A4. Part B: I5, I6, I7, I8, I9, I10, F4, F5, F6, F7.

### Phase 4: core concepts

**Goal:** one page explains the mental model that every other page assumes.

1. Write a concepts page: Application Dictionary, Tenant and Organization, table naming and prefixes, model classes (X_, I_, M), document status and actions.
2. Add a decision table: callout, event handler, model validator or process.
3. Introduce ZK for developers who know other web frameworks.

**Questions:** C4, D1, D2, D6, I12, F8.

### Phase 5: how-to content out of release notes

**Goal:** answers that exist only in release notes get an evergreen page in the reader's section. The release note stays and links to it.

1. Initial Client Setup and roles and access (C7, C9).
2. CSV import (C12).
3. Themes and branding: rewrite the pre-9 themes page from the v8.2 and v12 release notes and the System Configurator keys (F9, F10).
4. Status line and HTML or Markdown widgets (F13).
5. Mobile and tablet use (F15).
6. Installing plugins with the Extension Manager (S11).
7. Upgrade path and breaking changes per version, linked from the upgrade guide (S14).
8. Memory and Java options, and the security keys in the System Configurator (S15).

**Questions:** C7, C9, C12, F9, F10, F13, F15, S11, S14, S15.

### Phase 6: new content for missing tasks

**Goal:** write the pages that do not exist. These need people with expert knowledge and take the longest, so they can start in parallel with the earlier phases.

1. **Consultant walkthroughs:** Order to Cash, Products and Price Lists, receiving and shipping, accounting basics (C3, C5, C8, C15).
2. **Operate in production:** production installation, database connection changes, ports and HTTPS, backup and restore, logs, upgrade from 12 to 14 (S4, S5, S7, S9, S10, S13).
3. **Developer gaps:**
   - debugging;
   - adding a column to an existing table;
   - testing, with AbstractTestCase;
   - the Javadoc link;
   - troubleshooting plugins.

   (D4, D5, D13, D14, D15.)
4. **Evaluator:** users and industries, project activity, comparison with other ERP systems, support and partners (E2, E3, E6, E11).

**Questions:** C3, C5, C8, C15, S4, S5, S7, S9, S10, S13, D4, D5, D13, D14, D15, E2, E3, E6, E11.

### Fixes not tied to a question

The checklist lists about 30 other findings. They do not change a grade, but readers notice them. Most can be done together with Phase 2:

- Outdated pages:
  - `plugin-maven-build.md` targets 7.1;
  - `fast-linux-dev-setup.md` uses `release-10`;
  - `docker.md` uses `--link` and no volume;
  - `install-prerequisites.md` uses `apt-key`.
- Page quality in Basic functional: empty headings and placeholders in `business-partner.md` and `window-handling.md`.
- Stale link titles: "Developing Plug-Ins Without Affecting the Trunk".
- A visible TODO in `system-configurator.md`.

## How to re-measure

1. Build the docs map: `python3 .agents/skills/docs-persona-test/scripts/docmap.py . --if-stale`. It lists the sidebar, click depth per persona, links between sections, metadata problems and every line that states a version. It is generated and never committed.
2. Run the persona test with the `docs-persona-test` agent skill, or by hand with [question-checklist.md](../../question-checklist.md). Reviewers get only the question texts, not earlier grades.
3. The run records the commit, grades every question, logs each grade change with its reason, and recounts the totals.
4. Compare the new totals with this baseline: 16 ✅, 40 🟡, 17 ❌, 17 🔀 at `d5b1abc7f`.
5. Before Phase 6, check the question list against real community questions, and add the frequent ones that are missing.
