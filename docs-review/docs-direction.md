# Direction for the iDempiere documentation

This document proposes where docs.idempiere.org should go over the next releases, and how to get there in small steps. It builds on the persona review of November 2026 and on what the repository already has.

- Evidence: [persona-review-2026-11.md](./persona-review-2026-11.md) (method, scorecard, action plan) and [control-checklist.md](./control-checklist.md) (every question and grade)
- Facts to confirm first: [facts-sheet-2026-11.md](./facts-sheet-2026-11.md)
- Status: proposal for the maintainers

## Why a direction

16 of 90 reader questions get a complete answer where the reader looks first. The review found that the cause is not the site's look or its navigation. Readers fail because answers are missing, partial, only in release notes, or stated differently on two pages.

Well-regarded product documentation, such as Vercel's, Cube's or sites built with GitBook, shares a few habits that prevent exactly these problems. Most of them fit this site's Docusaurus setup and its volunteer contributors. Several are already started here.

## Principles

1. **Every page has one job.** A reader can tell from the title whether the page teaches, explains, shows how to do a task, or lists facts.
2. **Release notes describe a change. Evergreen pages hold the current truth.** A release note says what changed in version N and links to the page that describes how it works today.
3. **Each fact lives in one place.** Version numbers and requirements come from data, not from prose typed on many pages.
4. **Reference is generated from the source when possible.** Generated reference cannot drift from the product.
5. **Structure follows content.** New sections are added when there is content for them. Existing pages move when they are rewritten, not all at once.
6. **Quality is checked, not hoped for.** Checks run in CI, and the persona test measures the result each release cycle.

## 1. Page types

The page types follow the Diátaxis framework, which most modern documentation uses in some form.

| Type | Answers | Example | Template today |
|---|---|---|---|
| Get started | "Show me it working in 10 minutes" | Run iDempiere with Docker and log in | None |
| Tutorial | "Teach me by doing" | Build your first plug-in | None |
| How-to | "How do I do X?" | Enter a Sales Order and complete it | `how-to.md` |
| Concept | "How does it work?" | The Application Dictionary | `concept.md` |
| Reference | "What exactly is X?" | SysConfig keys, platform requirements | `reference.md` |
| Troubleshooting | "Why does X fail?" | A bundle does not resolve | None |
| New feature | "What changed in version N?" | A feature added in 14 | `new-feature.md` |
| Migration note | "What must I do to upgrade?" | Breaking changes in 14 | `migration-note.md` |
| Plug-in | "What does this plug-in do?" | Field Event Rules | `plugin.md` |

What to do:

1. Add templates for Get started, Tutorial and Troubleshooting.
2. Every new page starts from a template. `AGENTS.md` and the documentation standards already say so.
3. Rewrite existing pages into these types when they are touched, not in one campaign.

### The release-notes rule

Today the release notes do two jobs: they record a change, and they are often the only place a feature is explained. 437 of 518 pages are release notes, and 17 of the open questions are answered only or mostly there.

The rule:

1. A new feature page records the change and links to the evergreen page that explains the feature.
2. If no evergreen page exists, the feature author adds one, or extends an existing how-to, concept or reference page.
3. When an older release note is the only explanation of a topic, its content moves into an evergreen page. The release note stays and links to it.

The `superseded_by` frontmatter field already exists for this link.

## 2. Target structure

The long-term structure groups pages by what the reader is doing:

| Section | For | Contains |
|---|---|---|
| Get started | Everyone, evaluators first | What iDempiere is, the demo, a Docker install, where to go next |
| Use | Consultants and end users | How-tos for business flows, concepts such as document actions |
| Administer | Sysadmins | Install, operate, upgrade, secure, troubleshoot |
| Develop | Plug-in developers | Tutorials, how-tos, concepts, plug-in reference |
| Integrate | Integrators and frontend developers | REST, authentication, webhooks, worked examples |
| Reference | Everyone | Platform requirements, SysConfig, Application Dictionary, APIs |
| Releases | Everyone | New features, migration notes, changelogs, the docs changelog |

### How to get there

A one-time move of all pages was tried on a branch in October 2026. It did not improve the score, and it was expensive to keep in sync with ongoing work. The path below avoids both problems:

1. **Add sections that do not exist yet:** Integrate and Reference. Nothing moves.
2. **Move a page when it is rewritten.** A release note rewritten as a how-to lands in its target section. The old URL redirects.
3. **Rename existing sections last.** "Basic installation" becomes "Administer" once most of its pages follow the page types.
4. **Measure before each step.** The persona test shows whether "the answer is in another section" has become a main reason questions fail. Only then is a larger move worth its cost.

## 3. One source for each fact

Today the stable version is 12 on some pages and 13 on others, and the minimum PostgreSQL version is 10, 11, 13 or 14. These conflicts make 9 questions fail. Fixing the pages once is not enough: the next release would bring them back.

1. A maintainer confirms the values in the [facts sheet](./facts-sheet-2026-11.md).
2. `platform-requirements/*.yml`, which already feeds the Compare versions page, becomes the only source for: stable and development version, Java, PostgreSQL, Oracle and the Docker image tag.
3. Small MDX components insert these values into pages, for example the current stable version or the minimum PostgreSQL version of a release line.
4. A check in CI reports version numbers typed into prose outside release notes. The docs map already finds them.

## 4. Generated reference

Hand-written reference falls behind. The System Configurator page has about 8,500 words and already misses the keys added in version 13.

| Reference | Source | Benefit |
|---|---|---|
| SysConfig keys | `AD_SysConfig` records and their descriptions | Complete and current for each release |
| REST API | The OpenAPI document of the REST plug-in | Endpoints, parameters and examples that match the code |
| Windows, fields and processes | Help texts in the Application Dictionary | Reference for consultants without writing it twice |
| Java API | The published Javadoc | One link instead of none |

The SysConfig reference is the best first candidate: high value, the data exists, and the current page shows the cost of maintaining it by hand.

## 5. Navigation and page design

These patterns are common in modern documentation and supported by Docusaurus:

1. **Section landing pages organised by task**, such as "I want to install for production" or "I want to build a plug-in", instead of a generated list of child pages.
2. **On every page:** a title that names the task, prerequisites at the top, one task per page, and "Next steps" at the bottom.
3. **Tabs for alternatives**, such as PostgreSQL or Oracle, Docker or installer, Eclipse or IntelliJ, instead of near-duplicate pages.
4. **A version badge** from the `applies_to` field, instead of copying the whole site per version. One stable line plus master does not justify full versioning.
5. **A front door that states facts.** The introduction says what iDempiere is, its license, modules and tech stack, and links to the demo with its login.

## 6. Ready for AI readers

The site already publishes `llms.txt`, `llms-full.txt` and a Markdown copy of each page. Next:

1. Group `llms.txt` by section and page type, with current pages before release notes.
2. Link it from the site and from `robots.txt`, so agents find it.
3. Replace the about 70 boilerplate descriptions ("X: a New Feature in iDempiere N") with real one-line summaries.

## 7. Quality system

A community-written site stays trustworthy only if quality is checked continuously.

| Area | Today | Next |
|---|---|---|
| Style | Documentation standards, Vale, markdownlint | Keep |
| Links | Link check workflow, broken internal links fail the build | Keep |
| Frontmatter | Schema check: strict for new pages, invalid values fail for changed pages | Add `type` and `audience` fields |
| Structure | None | Docs map checks in CI: duplicate `sidebar_position`, pages nothing links to, version numbers outside the facts source |
| Ownership | `owner` field in the schema, no `CODEOWNERS` file | A `CODEOWNERS` entry per section, so every change has a reviewer |
| Freshness | `last_reviewed` on 33 pages | A report of pages not reviewed for a release cycle |
| Feature workflow | The core pull request template asks for documentation | Ask for the evergreen page as well as the new feature page |
| Measurement | Persona test, baseline 16 of 90 | Run each release cycle, add real reader questions from site search, page comments and the forum |

The number to track is ✅ in the persona test. The goal is that every question reaches it.

## Roadmap

The six phases of the [action plan](./persona-review-2026-11.md#action-plan) are the first steps of this direction:

| Phase | Starts this part of the direction |
|---|---|
| 1. Settle the conflicting facts | One source for each fact |
| 2. Front door, navigation and metadata | Navigation, AI readers, quality checks |
| 3. Integration section | Target structure, the first new section |
| 4. Core concepts | Page types: concept pages |
| 5. How-to content out of release notes | The release-notes rule |
| 6. New content for missing tasks | Page types: how-tos and tutorials |

Generated reference can start in parallel, beginning with SysConfig.

## Decisions for the maintainers

1. **Adopt the page types and the release-notes rule.** The rest of the direction builds on them.
2. **Agree on the target structure as a direction**, reached step by step, not as a one-time move.
3. **Make `platform-requirements` the source for version facts**, after confirming the facts sheet.
4. **Choose the first generated reference.** The proposal is SysConfig.
5. **Name an owner for each section**, for reviews and for the freshness report.
