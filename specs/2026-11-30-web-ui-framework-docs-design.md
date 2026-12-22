# Design: Web UI framework documentation

Status: draft for approval
Date: 2026-11-30
Branch: `docs/web-ui-framework` (worktree `~/wt/docs.idempiere.org/docs-web-ui-framework`)

## Intent

docs.idempiere.org explains how to change the *look* of the web UI (themes, CSS styles, font icons) but not how the UI *works*. No page says what each field type does, how the user moves through windows, tabs, toolbar, find and zoom, or where each part can be configured or extended. That knowledge lives only in the ZK client code (`org.adempiere.ui.zk`) and in scattered New Feature pages.

The new section documents the web UI as a framework: each field type and each navigation component, how it behaves, how a consultant configures it without code, how a developer extends it, how it compares with current UX standards, and a real example.

Readers: consultants who set up windows for customers, and developers who build plugins or another client that should behave the same way. The user did not say which comes first, so every entry serves both: behaviour is written precisely enough to act as a spec, then configuration, then extension.

## Goals

- One place that answers "what does this field or component do, and how do I change it".
- Behaviour described per context where it differs: window form view, grid view, process parameter, info window, mobile.
- Every extension point named with its exact interface and the AD window or SysConfig key that drives it.
- A UX comparison and one reproducible example per page.

## Non-goals

- Themes and CSS. Those pages exist; the new section links to them under "Look".
- End-user tutorials (step-by-step "how to enter a Sales Order"). `basic-functional/` covers that.
- Proposing core changes. Gaps found against UX standards are stated as facts; tickets are a separate task.
- The drift fixes found earlier (`FDialog` in `plugin-user-panel-menu.md`, `ZK_THEME` default in `plugin-webui-themes.md`, ZK 8 javadoc links in `styles-on-fields.md`). Separate small change.

## Anti-goals (would make this a failure even if pages exist)

- Behaviour that is guessed, or copied from the `poc/inline-field-errors` branch. Every claim must be checked in upstream code.
- Thirty near-identical pages that repeat the same "Configure" text.
- Marketing tone or the banned words in `docs/documentation-standards.md`.

## Constraints

- Source of truth: upstream iDempiere `master`, read in the detached worktree `~/wt/idempiere/upstream-master-read` (commit `5228e70c2f`, 2026-11-30, ZK 10.3.0.1). Never the local `poc/inline-field-errors` checkout.
- Where code does not settle a behaviour, write `<!-- TODO: verify — ... -->` and list it for the user. Do not fill gaps (AGENTS.md).
- Follow `docs/documentation-standards.md`: first `#` heading is the title, sentence-case headings, no em dashes, admonitions not bold warnings, no `:::caution`, iDempiere entities capitalized, `=>` for subtab paths.
- Start pages from `docs/_templates/` (reference or concept, see below).
- `npm run build` must pass, and its warnings must be read.
- No commit or push without the user's confirmation. Commits use Conventional Commits (`docs(web-ui): ...`). PR base branch is asked at the end.

## Approaches considered

| | Approach | Trade-off |
|---|---|---|
| **A (chosen)** | One page per group: about 10 field-group pages and about 12 navigation pages, in a new top-level section | Shared behaviour and extension points written once. A single display type gets an anchor, not its own URL. |
| B | One page per display type (about 35) plus navigation pages | Own URL per type, but most pages would repeat the same configure/extend text and age badly. |
| C | Two large reference pages with tables | Fastest, but behaviour and extension depth do not fit in table cells. |

The user picked A.

## Structure

New folder `docs/web-ui/` with `_category_.json` (label "Web UI framework", generated index with a one-paragraph description). Sidebar position 65, between Widgets & Quick Info (60) and Functional (70). Position 60 is taken; existing sections are not renumbered. (Builder-check call.)

```
docs/web-ui/
├── _category_.json
├── fields/
│   ├── _category_.json
│   ├── how-fields-work.md        (concept: the shared field model)
│   ├── text.md
│   ├── numbers.md
│   ├── dates-and-times.md
│   ├── yes-no-and-buttons.md
│   ├── lists.md
│   ├── table-and-search.md
│   ├── multiple-selection.md
│   ├── compound-fields.md
│   └── media-and-special.md
├── navigation/
│   ├── _category_.json
│   ├── desktop-and-menu.md
│   ├── windows-and-tabs.md
│   ├── form-and-grid-view.md
│   ├── toolbar.md
│   ├── find-and-saved-queries.md
│   ├── zoom-and-record-info.md
│   ├── info-windows.md
│   ├── quick-entry.md
│   ├── process-dialog.md
│   ├── forms.md
│   ├── messages-and-notifications.md
│   └── keyboard-shortcuts.md
├── zk-components-and-editions.md (wrapper layer → ZK classes, CE vs EE features, what a plugin with commercial ZK components would take; licence questions flagged for legal review)
└── look.md                       (short page linking the existing theme/style pages)
```

### Field groups (upstream `DisplayType` constant → ZK editor)

| Page | Display types |
|---|---|
| text | String, Text, TextLong, Memo, URL, JSON, FilePath, FileName, PrinterName; encrypted columns (`WPasswordEditor`); HTML (`WHtmlEditor`) |
| numbers | Integer, Number, Amount, Quantity, CostPrice |
| dates-and-times | Date, DateTime, Time, TimestampWithTimeZone, TimeZoneId |
| yes-no-and-buttons | YesNo, Button (process, DocAction, Posted, record buttons) |
| lists | List, RadiogroupList |
| table-and-search | Table, TableDir, Search and their UU variants; validation rules, autocomplete, zoom, quick entry |
| multiple-selection | ChosenMultipleSelectionList/Table/Search, SingleSelectionGrid, MultipleSelectionGrid |
| compound-fields | Location, Locator, Account, PAttribute, Assignment, Payment |
| media-and-special | Image, ImageURL, Binary, Chart, DashboardContent, Color, RecordID, RecordUU, SchedulerState; ID, UUID and RowID listed as not user-facing |

The builder maps each type to its editor class from `WebEditorFactory` / `DefaultEditorFactory` and corrects this table if the code says otherwise.

`how-fields-work.md` covers what all fields share, so group pages do not repeat it: `GridField` and context variables, display / read-only / mandatory / default logic, callouts and dependent fields, validation rules, AD_Style on field and label, help and the field context menu, the `WEditor` lifecycle, and how the same field renders in each context (form, grid, process parameter, info window, mobile).

## Page layout

Field-group pages and navigation pages use the same sections, in this order:

1. Intro: one or two sentences, and the versions it applies to.
2. `## Behaviour`: what the user sees and what happens on input, focus, change and save. Subsections per context only where behaviour differs. For field groups, one `###` per display type with an anchor.
3. `## Configure`: what a consultant sets without code: AD windows and fields, SysConfig keys (link to `basic-development/system-configurator`), role settings.
4. `## Extend`: interfaces and classes a developer uses, with a short code sketch only where an existing plugin page does not already show one (link instead).
5. `## ZK components`: table of the iDempiere classes on the page, the ZK component each extends, its docs.zkoss.org reference link, and edition notes (features that need ZK EE; iDempiere ships CE). Added at the user's request (ZK resources).
6. `## Compared with UX standards`: a short table against the one to three standards that matter for that page, chosen from WCAG 2.2 AA, SAP Fiori, IBM Carbon, Material 3, GOV.UK Design System, Nielsen heuristics and ISO 9241-110. Each row names the exact criterion or guideline with a link, and the builder reads that source before writing the row. Facts only: what matches, what differs. (Builder-check call.)
7. `## Example`: one example on GardenWorld demo data, so a reader can reproduce it.
8. `## Related pages`.

Frontmatter follows the reference/concept templates: `description`, `tags`, `applies_to`, `last_reviewed`, `sidebar_position`. `how-fields-work.md` and `look.md` use the concept template, all others the reference template.

## Delivery

Two steps, so the format can be corrected before it is repeated 20 times:

1. Pilot: section skeleton (`_category_.json` files), `how-fields-work.md`, `table-and-search.md`, `windows-and-tabs.md` and `zk-components-and-editions.md`. The user reviews these.
2. The remaining pages, in the order fields then navigation, each verified against code.

## Left to the builder

- Exact sidebar positions inside the section.
- Which display types merit a full `###` versus a row in a short table (internal types).
- Wording of examples, as long as they run on GardenWorld.
- Splitting a page that grows past a readable length, with a note to the user.

## Open with the user

- Screenshots: the standards page expects them for UI pages, and they need a running iDempiere. Pilot pages will carry `<!-- TODO: screenshot -->` placeholders unless the user provides an instance.

---

## Revision 2026-11-30: design-system format (supersedes "Structure" and "Page layout" above)

The user reviewed the technical pilot ("looks like a full tech doc") and a UX-writer rewrite ("still a tech doc"), then the design-system proof of concept in `docs/web-ui/design-system-draft/` ("looks much better"). The section now follows the pattern of design systems such as SAP Fiori, IBM Carbon and Material, applied to what iDempiere already has: the docs set the ground rules for using the existing ZK CE components well.

### Readers and purpose

Consultants who set up back-office windows come first. Developers get the same page, with their detail folded away. Every component is shown in the back-office flows where it is used (order to cash, procure to pay, master data, forms).

### Section structure

- `index` gallery: Start here (principles), Fields, Containers and navigation, Back-office flows. Cards with a drawn preview and a status (Draft, Planned).
- `principles`: the eight principles of the web client, each with "For you" advice.
- One page per component (Search, Table Direct, Table, List, Date, Amount and quantity, Yes-No and buttons, ...; Window and tabs, Info Window, Messages, ...).
- One page per flow (Order to cash, Procure to pay, Master data): the components users touch at each step.
- `zk-components-and-editions` stays as developer reference; "Using commercial ZK components from a plugin" moves to its own page.

### Component page pattern

1. Header (`ComponentHero`): one-paragraph summary, drawn preview, key facts (display type, stores, opens, applies to).
2. Where users meet it: flow, window, fields.
3. Anatomy: drawn preview with numbered parts and what each part does.
4. When to use it / Use something else when.
5. Modes: each configuration mode with **Set** and a **Real example** from a standard window.
6. Behaviour: "When the user... / What happens" table; `:::warning` for surprises.
7. Guidelines: Do/Don't cards plus short bullets.
8. Accessibility: standard, verdict (Meets / Partly / Gap), what the user experiences.
9. For developers: `<details>` with how it is built, extension points, ZK components.
10. Related.

The technical facts from the pilot reference pages (`fields/how-fields-work`, `fields/table-and-search`, `navigation/windows-and-tabs`) move into the matching component pages and their developer folds. No separate reference pages, so nothing is written twice. `how-fields-work` becomes the "Fields" principles page for the shared field logic.

### Real examples

Examples come from standard windows and the core Application Dictionary only: entries with `EntityType = 'D'`. The local database (`local-idempiere-db`, GardenWorld on a CloudEmpiere v14 build) is read-only and contains local customizations (entity types such as `MM02`); those are never used as examples. Anything that may be a local setting gets a TODO until checked against upstream.

### Building blocks

`src/components/DesignSystem/` (React + CSS module, no config change): `ComponentHero`, `Usage`, `DoDont`/`Do`/`Dont`, `Anatomy`/`Marker`, `Verdict`, `Gallery`/`Card`, and the drawn mocks `MockField` and `MockDialog`. Mocks stand in for screenshots until a GardenWorld instance is available. Pages are `.mdx`.

### Open

- Guidelines (Do/Don't) are new recommendations, not documented facts. They are derived from verified behaviour, but the community should review them. Pages carry a Draft note until then.
- Screenshots and runtime checks (screen reader output, real keyboard behaviour) need a running instance.
