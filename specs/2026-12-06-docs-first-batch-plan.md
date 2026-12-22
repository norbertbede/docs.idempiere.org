# Web UI design system docs, first batch: implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Write the first batch of design-system pages for the iDempiere web client on docs.idempiere.org,
defining the repeatable patterns that the later `idempiere-zk-designsystem` skill enforces.

**Architecture:** MDX pages in `docs/web-ui/design-system-draft/` (unlisted, Draft note), each in the
component page pattern of `search-field.mdx`, drawn with the React building blocks in
`src/components/DesignSystem/`. Every behaviour claim is checked in upstream iDempiere code. The older
pilot pages (`fields/`, `navigation/`) are folded into the new pages and deleted.

**Tech Stack:** Docusaurus 3.10.1, MDX, React (existing `DesignSystem` components), markdownlint-cli2
0.23.2, Vale, `scripts/check-frontmatter.js`.

**Spec:** `specs/2026-12-06-zk-design-system-and-skills-design.md` (sections *Direction and role*,
*Design § 1 and § 2*, *Anti-slop detection*), and `specs/2026-11-30-web-ui-framework-docs-design.md`
(*Revision 2026-11-30: design-system format*). Executors read both.

## Global Constraints

- Repo: `~/wt/docs.idempiere.org/docs-web-ui-framework`, branch `docs/web-ui-framework`, community repo:
  no Linear issue, nothing CloudEmpiere-specific on any page (no `cloudempiere`, `CLDE`, `CLD-`).
- Source of truth for behaviour: upstream iDempiere in `~/wt/idempiere/upstream-master-read`
  (commit `5228e70c2f`, ZK 10.3.0.1 CE). Never the CloudEmpiere fork, never the `poc/inline-field-errors`
  branch, never local database customizations (only `EntityType = 'D'` examples, GardenWorld records).
- Where code does not settle a claim: `<!-- TODO: verify — … -->`, listed for the user. Never fill gaps.
- `docs/documentation-standards.md`: first `#` heading is the title, sentence-case headings, no em
  dashes, admonitions not bold warnings, no `:::caution`, iDempiere entities capitalized, `=>` for
  subtab paths, every code block has a language.
- Frontmatter on every page: `unlisted: true`, `sidebar_label`, `description`, `tags`,
  `applies_to: ">=14"`, `last_reviewed: 2026-12-06`, `design_system:` (below).
- **Page template** (UX review, 2026-12-06; the same for docs pages and, later, skill blocks; omit a
  section only when it has nothing true to say, keep the order): `ComponentHero` (summary, meta,
  drawing) → Draft `:::info` → `## When to use` (`Usage`) → `## Anatomy` → `## States and variants`
  (the states checklist: empty, loading, error, read-only or processed, no permission, many rows; then
  form view, grid view, process parameter, Info Window criteria where they differ) → `## Behaviour` →
  `## Keyboard and accessibility` (`Verdict`) → `## Wording` → `## Look` (tokens, marked descriptive:
  "for reading the theme, not for use in code") → `## Do and don't` (`DoDont`) →
  `## In the business flow` → developer fold `<details><summary>For developers</summary>` (classes,
  extension points, ZK components with an Edition column, ending with the canonical code shape) →
  `## Related pages`.
- **Frontmatter metadata:** one key `design_system:` with `kind` (principles | foundation | floorplan |
  component | pattern), `origin` (zk | idempiere), `classes` (list), `edition` (CE), `status` (draft).
- **No slop on the pages themselves:** no emoji, no decorative drawings; previews use `MockField`,
  `MockDialog`, `MockPanel` or plain text. Do/Don't cards describe real back-office misuse, not taste.
- Do/Don't entries are recommendations: every page keeps the Draft note saying the community reviews them.
- No commit and no push without the user's approval (task 12).

### Page checks (every task runs these on its pages)

```bash
cd ~/wt/docs.idempiere.org/docs-web-ui-framework
node scripts/check-frontmatter.js --strict <page>          # expect: no errors
npx --yes markdownlint-cli2@0.23.2 <page>                   # expect: 0 errors
vale <page>                                                 # expect: 0 errors (brew install vale once)
grep -nP '[\x{1F300}-\x{1FAFF}\x{2600}-\x{27BF}]' <page>    # expect: no output (no emoji)
grep -n '—' <page>                                          # expect: no output (no em dash)
grep -niE 'cloudempiere|clde|cld-' <page>                   # expect: no output
```

Fact check: the task's page carries, at the end of the developer fold, an HTML comment
`<!-- Checked against upstream 5228e70c2f: <file:line>, … -->` listing the code behind each behaviour
claim. A reviewer opens two of them at random and confirms them.

Build (once per task, after its pages pass): `npm run build`. Expect `[SUCCESS]`; read every warning
about the task's pages (broken links, MDX) and fix them.

## Review Focus

- **A claim true in the fork but not upstream** (CLDE editors, CLDE dashboard, fork SysConfig keys):
  the reader on a stock install sees something else. Each task's fact check cites upstream paths only;
  task 12 greps all pages for class names that exist only in the fork
  (`grep -rhoE '\b(Clde|CLDE)[A-Za-z]+' docs/web-ui` → no output).
- **Theme mismatch**: pages say "iceblue_c theme" while upstream `zk.xml` sets
  `org.zkoss.theme.preferred` to `breeze`. Task 1 settles the default theme from code and every page
  states the same one.
- **EE components presented as available**: a reader tries `stepbar` and gets a runtime error on CE.
  Every developer fold's ZK component table has an Edition column; task 12 checks that no page
  recommends a component whose row says PE or EE.
- **Broken links between draft pages** once pilot pages are deleted: task 11 replaces links before
  deleting, and the build in task 12 must report no broken links.
- **Mobile and grid contexts forgotten**: a field behaves differently in grid view and on mobile.
  Each field task's `## Variants` lists form view, grid view, process parameter and Info Window
  criteria, each with a fact or a TODO.

---

### Task 1: Fix what exists (index, Search page)

**Files:**
- Modify: `docs/web-ui/design-system-draft/index.mdx` (Start here card preview)
- Modify: `docs/web-ui/design-system-draft/search-field.mdx` (meta `Look`, the TODO at line ~243)

**Interfaces:**
- Produces: the default theme name, as decided here, used by every later page's `Look` meta and
  `## Design tokens` section.

- [ ] **Step 1:** Replace the `📐` preview of the "Web UI principles" card with a non-emoji preview
  (plain text or a `MockPanel`).
- [ ] **Step 2:** Settle the default theme: read `org.adempiere.ui.zk/WEB-INF/zk.xml` (line ~128,
  `breeze`) and `ThemeManager` (the `ZK_THEME` SysConfig default) in upstream. Write the result into the
  Search page's `Look` meta and its `## Design tokens` section; if both apply (base and theme), say so.
- [ ] **Step 3:** Resolve the Search page TODO (Autocomplete default on Sales Order and Purchase Order
  Business Partner; Tree Farm Inc. location in clean GardenWorld) from upstream AD migration data, or
  leave the TODO and list it for the user.
- [ ] **Step 4:** No Marble content anywhere: iDempiere does not ship it (user, 2026-12-06). The editions page stays about ZK 10.3 CE; its existing table rows that name a ZK 11 change stay as they are.
- [ ] **Step 5:** Run the page checks and the build on the two files. Expected: all clean.

### Task 2: Principles: how the client works, and design principles

**Files:**
- Modify: `docs/web-ui/design-system-draft/principles.mdx`
- Read (fold in): `docs/web-ui/fields/how-fields-work.md`

**Interfaces:**
- Produces: anchors `#how-the-client-works`, `#design-principles`, `#how-fields-work`; used by tasks 3–12.

- [ ] **Step 1:** Rename the eight sections into `## How the client works` with `###` subsections (facts,
  "For you" lines kept). Fact-check the keyboard claim ("most toolbar actions have Alt shortcuts", "Enter
  in an empty Search field opens its Info Window") in upstream (`ADWindowToolbar`, `WSearchEditor`, key
  listener code) and add the fact-check comment, or reword to what code shows.
- [ ] **Step 2:** Add `## Design principles`, six, each one sentence of rule, one of trade-off, one "For
  you": density over whitespace; the dictionary before code; inline feedback before a dialog; every
  state designed; fewer server round trips (each ZK event goes to the server: prefer `onChange` to
  `onChanging`, page large lists); role-based content. Plus the rule "Don't decorate": no banners,
  decorative cards, emoji or colours outside the theme.
- [ ] **Step 3:** Add `## How fields work`: consultant summary of the shared field logic (model, logic
  table, dependent fields, callouts, value lifecycle, contexts table) with the developer detail and the
  Configure and Extend tables in a `<details>` fold, from `how-fields-work.md`.
- [ ] **Step 4:** Add `## The design system at a glance`: the revised hierarchy (principles →
  floorplans → blocks and interaction patterns → components → foundations), one stock example each,
  links to the pages of this batch. Frontmatter: `last_reviewed: 2026-12-06`, `design_system: {kind:
  principles}`.
- [ ] **Step 5:** Page checks and build. Expected: clean.

### Task 3: Foundations page

**Files:** Create: `docs/web-ui/design-system-draft/foundations.mdx`

**Interfaces:**
- Consumes: theme facts of task 1.
- Produces: anchors `#colour-roles`, `#spacing-and-density`, `#icons`, `#layout`, `#states`; every later
  page's `## Look` links `foundations#colour-roles`, `## States and variants` links `foundations#states`.

- [ ] **Step 1:** Describe the existing iceblue_c theme on the breeze base, no new design:
  `## Type` (base size and font stack from `theme.css.dsp`); `## Spacing and density` (paddings and
  heights the theme sets, the mobile and small-width keys); `## Colour roles`: a table role → `--zk-*`
  variable → value, roles at least primary, text, surface/background, input border, focus, read-only,
  mandatory, error, grid header; the note "for reading the theme, not for use in code: code uses theme
  `sclass` names"; `## Icons` (theme resources, `ThemeManager.getThemeResource`, the font-icon key
  `ZK_THEME_USE_FONT_ICON_FOR_IMAGE` and its default); `## Layout` (`hflex`/`vflex`, the iDempiere
  `FlexHlayout`/`FlexVlayout`, `Grid`/`GridFactory` for parameter layouts, `Borderlayout`); `## Elevation
  and motion` (what the theme has; no shadows added by pages); `## States`: the checklist with how
  the client shows each state today (fact-checked or TODO).
- [ ] **Step 2:** Every value from upstream files with the fact-check comment
  (`org.idempiere.zk.iceblue_c.theme/src/web/theme/iceblue_c/css/*.css.dsp`, `ITheme`, `ThemeManager`,
  `MSysConfig`).
- [ ] **Step 3:** Page checks and build. Expected: clean.

### Task 4: Content page

**Files:** Create: `docs/web-ui/design-system-draft/content.mdx`

**Interfaces:** Produces: anchors `#voice`, `#labels-and-buttons`, `#messages`, `#numbers-and-dates`;
linked by every later page's `## Wording`.

- [ ] **Step 1:** `## Voice` (plain, short, no exclamation marks, no marketing verbs: reuse the words to
  avoid of `documentation-standards.md`); `## Where texts live` (AD_Element and its translations for
  fields, AD_Message for code texts, `Msg.getMsg`, `Msg.translate`, `Msg.getElement`, `Util.cleanAmp`
  for `&` mnemonics); `## Labels and buttons` (element names, verbs on buttons, the standard
  `ConfirmPanel` actions); `## Messages` (structure: what happened, why, what to do; which go to a
  dialog, the status line or next to the field, linking the Messages page of task 11);
  `## Numbers and dates` (formatting by the user's language and display type).
- [ ] **Step 2:** Fact-check `Msg` methods and `ConfirmPanel` action names in upstream.
- [ ] **Step 3:** Page checks and build. Expected: clean.

### Task 5: Floorplans page with screen-assembly recipes

**Files:** Create: `docs/web-ui/design-system-draft/floorplans.mdx`

**Interfaces:**
- Consumes: tasks 2–4 anchors.
- Produces: anchors `#object-page`, `#list-report`, `#worklist`, `#overview`, `#wizard`,
  `#process-dialog`, `#report-viewer`, `#custom-form`; tasks 7–12 link their floorplan.

- [ ] **Step 1:** One `##` per floorplan with: what it is for; what produces it in stock iDempiere
  (window `ADWindow`/`ADTabpanel`; Info Window `InfoWindow`; worklist `WWFActivity` and the activities
  gadget `DPActivities`; overview: dashboard `DashboardPanel` gadgets; wizard `WSetupWizard`; process
  dialog: the process parameter dialog class, found in upstream; report viewer: `ZkReportViewer` or the
  class upstream uses; custom form `ADForm`/`IFormController`); the **recipe**: a numbered list of
  regions in fixed order, the blocks each must contain, and "nothing else in this region"; the **golden
  reference screen** (menu path, class, `<!-- TODO: screenshot -->`). Master-detail is not a floorplan:
  one sentence pointing to the object page's detail tabs.
- [ ] **Step 2:** Custom form recipe exactly: 1 parameter area (`Grid` of label and editor pairs),
  2 action row, 3 result area (`WListbox` with paging, or a pattern), 4 `ConfirmPanel`, 5 status line;
  states per the Foundations checklist.
- [ ] **Step 3:** Fact-check each class name in upstream; page checks and build. Expected: clean.

### Task 6: Search page on the new template

**Files:** Modify: `docs/web-ui/design-system-draft/search-field.mdx`

**Interfaces:** Consumes: tasks 2–5 anchors. Produces: the reference implementation of the template
for tasks 7–12.

- [ ] **Step 1:** Reorder to the page template: `When to use` directly after the hero; `States` and
  `Variants` merged into `## States and variants` with the full checklist (mark what does not apply);
  add `## Keyboard and accessibility`, `## Wording` (link `content`), rename `## Design tokens` to
  `## Look` with the descriptive note and a link to `foundations#colour-roles`; end the developer fold
  with the canonical code shape (the `new WSearchEditor(...)` call that `WAllocation.java:493` uses).
- [ ] **Step 2:** Frontmatter `last_reviewed: 2026-12-06`, `design_system: {kind: component, origin:
  idempiere, classes: [WSearchEditor], edition: CE, status: draft}`.
- [ ] **Step 3:** Index: link the new pages (principles, foundations, content, floorplans) in "Start
  here". `last_reviewed: 2026-12-06`.
- [ ] **Step 4:** Page checks and build on all PR 1 files. Expected: clean. This ends PR 1's content.

### Task 7: Window and tabs (object page)

**Files:**
- Create: `docs/web-ui/design-system-draft/window-and-tabs.mdx`
- Read (fold in): `docs/web-ui/navigation/windows-and-tabs.md`

**Interfaces:** Consumes: `floorplans#object-page`.

- [ ] **Step 1:** In the page template. Anatomy: tab bar, toolbar, form view, grid view (a mode),
  detail pane, status bar, record navigation. Behaviour: header and detail tabs, form/grid toggle, save
  and new, find, zoom, quick form. States: new, changed, read-only, processed, no permission, many rows.
  Business flow: Sales Order header and lines.
- [ ] **Step 2:** Page checks, fact-check comment, build. Expected: clean.

### Task 8: Info Window (list report)

**Files:** Create: `docs/web-ui/design-system-draft/info-window.mdx`

**Interfaces:** Consumes: `floorplans#list-report`, the Search page.

- [ ] **Step 1:** In the page template. Classes `InfoWindow`, `InfoPanel`, factory `IInfoFactory`.
  Anatomy: criteria, result grid, paging, process buttons, related info. Behaviour: opened from a Search
  field vs from the menu, multi-select, processes on selected rows, paging and query timeout. When to
  use: an Info Window before a custom search form.
- [ ] **Step 2:** Page checks, fact-check comment, build. Expected: clean.

### Task 9: Process dialog

**Files:** Create: `docs/web-ui/design-system-draft/process-dialog.mdx`

**Interfaces:** Consumes: `floorplans#process-dialog`, `principles#how-fields-work` (parameter context).

- [ ] **Step 1:** In the page template. Find the upstream classes (process parameter panel and dialog,
  `ProcessInfoDialog` for the result). Anatomy: description, parameters, run/cancel, result and log.
  Behaviour: mandatory parameters checked on start, background run and notification, print preview.
- [ ] **Step 2:** Page checks, fact-check comment, build. Expected: clean.

### Task 10: Forms (custom form)

**Files:** Create: `docs/web-ui/design-system-draft/forms.mdx`

**Interfaces:** Consumes: `floorplans#custom-form` (the recipe), `foundations`, `content`.

- [ ] **Step 1:** In the page template. When to use: only when a window, Info Window or process cannot
  express the task. Classes `ADForm`, `IFormController`, `CustomForm`, `IFormFactory`. The recipe from
  task 5 applied, with the allowed classes: the `org.adempiere.webui.component` wrappers, never raw
  `org.zkoss.zul` where a wrapper exists; texts through `Msg`; look through theme `sclass` names.
- [ ] **Step 2:** Do and don't from slop seen in custom forms: raw ZK widgets, inline colours and pixel
  sizes, hard-coded text, a home-made dialog instead of `Dialog`, a form that re-implements an Info
  Window, no empty state.
- [ ] **Step 3:** Page checks, fact-check comment, build. Expected: clean.

### Task 11: Messages and feedback

**Files:** Create: `docs/web-ui/design-system-draft/messages.mdx`

**Interfaces:** Consumes: `content#messages`, `foundations#states`.

- [ ] **Step 1:** In the page template. `Dialog` (`org.adempiere.webui.window`), the iDempiere
  `Messagebox` (a `Window`, not ZK's), status line, field error marks, ZK `Notification`, busy and
  loading indication. For each: when it appears, whether it blocks, how it is worded. When to use:
  inline or status-line feedback before a blocking dialog; a dialog only for a decision.
- [ ] **Step 2:** Page checks, fact-check comment, build. Expected: clean.

### Task 12: Patterns (interaction and screen patterns, Create From), index, pilot pages

**Files:**
- Create: `docs/web-ui/design-system-draft/patterns.mdx`
- Create: `docs/web-ui/design-system-draft/pattern-create-from.mdx`
- Modify: `docs/web-ui/design-system-draft/index.mdx`
- Delete: `docs/web-ui/fields/how-fields-work.md`, `docs/web-ui/fields/table-and-search.md`,
  `docs/web-ui/navigation/windows-and-tabs.md` and the then-empty `_category_.json` files

- [ ] **Step 1:** `patterns.mdx`: `## Interaction patterns` (find and saved queries, select rows then run
  a process, zoom and zoom across, document action, quick entry, attachments and notes), each verified
  in upstream (one line, its class, a link where the batch has a page; unverified ones get a TODO);
  `## Screen patterns` (Create From `WCreateFromWindow` with `ICreateFrom`/`ICreateFromFactory` in
  `org.adempiere.ui`; Generate From selection `WGenForm`; Match and allocate `WMatch`, `WAllocation`;
  Quick Form `WQuickForm`; Wizard `WSetupWizard`).
- [ ] **Step 2:** `pattern-create-from.mdx` in the page template, Invoice and Shipment "create lines
  from" as the business flow.
- [ ] **Step 3:** Index: galleries Start here (principles, foundations, content, floorplans), Containers
  (window, Info Window, process dialog, forms, messages), Patterns, Fields (Search draft; Lists, Date,
  Amount planned). Remove the "Back-office flows" gallery or relabel it "Reference flows (planned)".
- [ ] **Step 4:** Replace every link to the three pilot pages
  (`grep -rn 'fields/how-fields-work\|fields/table-and-search\|navigation/windows-and-tabs' docs src`
  → no output), then delete them.
- [ ] **Step 5:** Page checks, build. Expected: clean, no broken links.

### Task 13: Whole-batch check and hand-over

- [ ] **Step 1:** Page checks over `docs/web-ui/`, `npm run lint:frontmatter`, `npm run build`. Expected:
  clean.
- [ ] **Step 2:** Review Focus greps: `grep -rhoE '\b(Clde|CLDE)[A-Za-z]+' docs/web-ui` → no output;
  every developer fold has an Edition column; no page recommends a PE/EE component outside the
  editions page; `grep -rni 'marble' docs/web-ui` → no output; every page has a `## When to use` and a
  `## States and variants` with the checklist.
- [ ] **Step 3:** Collect every `TODO: verify` and `TODO: screenshot` into a list for the user.
- [ ] **Step 4:** Final whole-batch review by a fresh reviewer; one fix pass.
- [ ] **Step 5:** Show the user the pages (`npm start`, then stop the server) and the TODO list. Wait for
  their review.
- [ ] **Step 6:** After approval only: two commits on two branches, two PRs, nothing under `specs/`
  staged. PR 1, the foundation: `src/components/DesignSystem/`, `index.mdx`, `principles.mdx`,
  `foundations.mdx`, `content.mdx`, `floorplans.mdx`, `search-field.mdx`, `docs/web-ui/_category_.json`,
  `zk-components-and-editions.md`; `docs(web-ui): design-system foundation, principles, floorplans and
  the Search page`. PR 2 (branched from PR 1): tasks 7–12; `docs(web-ui): design-system pages for
  windows, Info Window, process dialog, forms, messages and patterns`. Ask the user for the PR base
  branch; do not push before that.
