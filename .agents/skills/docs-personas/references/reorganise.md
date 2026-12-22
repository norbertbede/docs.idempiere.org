# Reorganise the docs

## Overview

Work from one agreed direction, one section at a time, and let the persona test show whether each step helped. The direction is a proposal that the community maintainers have not adopted yet. Use it for this work, and do not describe it to them as decided.

- Target structure and page types: [direction.md](./direction.md)
- What each phase contains and which questions it can move: the [action plan](./archive/2026-11/persona-review.md#action-plan)
- Score: the questions in [question-checklist.md](./question-checklist.md), graded as in [run-test.md](./run-test.md). Use these questions, not a new set.

If the user asks for a different structure, show them what [direction.md](./direction.md) says about it, then do what they decide.

## Start pages

The start page of each persona is in the table in [SKILL.md](../SKILL.md#personas). A start page lists the reader's tasks, each linked to the one page that answers it. It does not repeat that page's content.

## One round

1. **Pick one section.** Default order: Integrate (action plan phase 3, part A), front door and sidebar order (phase 2), then phases 4, 5 and 6. Phase 1, the facts, runs in parallel because it waits for a maintainer.
2. **Check for overlap.** `gh pr list -R idempiere/idempiere.github.io --json number,title,files` and `git worktree list`. Tell the user about each file that is also changed there. If a command is not available, say that the check was not done.
3. **Measure before.** Run the [persona test](./run-test.md) for the personas of that section on the current commit. The recorded grades may be from an older commit.
4. **Add before you move.** Create the start page and links first. Move a page only when it is also being rewritten, or when the user names it. For a move the user names, do only the move and list the links you would add as suggestions.
5. **Verify.** Run the checks below.
6. **Measure after**, with the same questions and with reviewers who did not write the pages. When a persona has a new start page, first update its "Starts at" line in the checklist, and report that persona separately, because its start point changed.
7. **Report** the grades before and after, and the gaps that need an author. If no grade improved, or one got worse, tell the user and propose reverting.

For a single urgent move, steps 3 and 6 can wait until before the pull request. Tell the user they are still open.

Show the diff and wait for approval before committing. Use one commit per section, one per page move, and a separate one for the files of this skill.

## Adding a section

- `docs/<section>/index.md` is the start page. `_category_.json` holds only `label` and `position`, without `link`, as in `docs/translation-localization/`.
- `docusaurus.config.js`: add `<section>/**` to `includeOrder`, so the pages come early in `llms.txt`.
- `AGENTS.md`: add the folder to "Content Structure".

## Facts and gaps

| You find | Do |
|---|---|
| Two pages state different facts | List it under "Known contradictions" and in [facts-sheet.md](./facts-sheet.md). Do not repeat a disputed value on a new page |
| The answer exists only in a release note | Link to the release note now. List an evergreen page as follow-up |
| No page answers the question | Report it as a gap. Create no placeholder page |
| A detail you cannot confirm | `<!-- TODO: verify: question -->` |

## Moving a page or folder

These folders stay where they are, because the Compare versions page reads their paths: `docs/new-features/`, `docs/migration-notes/`.

For any other move, in one commit:

- [ ] `git mv`, and keep the `#` title. Page comments are matched by title.
- [ ] `redirects.js`: one entry per page and per category index page. Repoint existing entries whose `to` was the old path.
- [ ] `_category_.json`: update `link.slug`. Set a `position` no sibling uses. Decimals such as `1.5` work and avoid renumbering. Keep the label, and suggest a new one if it no longer fits.
- [ ] Inbound links: `git grep` the old path in `docs/`, `src/`, `docusaurus.config.js` (footer, `includeOrder`), `AGENTS.md` and [facts-sheet.md](./facts-sheet.md). The persona test updates the checklist. Leave [archive/](./archive/) as it is. Also search for the section's name in plain text.
- [ ] Old `.md` addresses: redirects cover HTML pages only, so the Markdown copy of a moved page returns 404 at its old address. Tell the user.
- [ ] Docs changelog: test it as described below.

### Test the docs changelog

`/updates` is built from committed history, so an uncommitted move does not show there. Commit the move in a temporary clone outside any `node_modules` folder, build it, and compare `/updates` with a build of the commit before.

Known problem: `folderMoves()` in `plugins/docs-changelog/index.js` compares top folders only. When a subfolder moves to another top folder, some older entries of the folder it left get the new section's label. If you see this, show the user the wrong entries and propose a fix to the plugin as its own commit.

## Checks

- `npm run build`: fails on broken internal links, only warns on broken `.md` links and anchors. Read the warnings.
- `node scripts/check-frontmatter.js --strict <new pages>`. For moved pages, run it without `--strict`. Then `npx --yes markdownlint-cli2@0.23.2 --no-globs <new and moved pages>`. Problems that the page had before the move can stay.
- `/upgrade/compare` in the built site still lists the features.

## Preview or upstream

A preview branch may combine several branches. A pull request to the community repository starts from `upstream/main`, holds one section, and links only to pages that exist upstream.
