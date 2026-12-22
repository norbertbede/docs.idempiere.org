# Docs control checklist

A task-based test of the documentation. Each question is one that a real reader asks. For each, try to answer it from the site the way that reader would: start at the sidebar section for their role, read its landing page, then follow the sidebar. Use site search only as a fallback.

Re-run this checklist after every round of documentation changes and update the grades. The `docs-persona-test` agent skill in `.agents/skills/docs-persona-test/` runs it.

## Grades

Apply the first row that matches, top to bottom.

| Grade | Rule |
|---|---|
| ❌ | No page answers it, including search |
| 🔀 | Two pages give conflicting answers, or the answer is only in another persona's start section, or a page needed first comes later in the sidebar |
| 🟡 | The answer is partial, or only in release notes, or needs 3 or more hops from the start section's landing page, or only findable with search |
| ✅ | A complete answer on a page reachable from the start section's landing page in 2 hops or fewer |

A hop is one click: a category card, a sidebar item, or a link inside a page. A grade changes only when the docs change or a different rubric row applies.

Release notes are `docs/new-features/`, `docs/release-changelogs/` and `docs/migration-notes/`. They are shared by all personas. An answer found only there is 🟡 ("only in release notes"), not 🔀 ("another persona's start section").

Clarifications, added on 2026-11-19 after two runs on the same commit disagreed on 8 questions:

1. "Only in another persona's start section" applies only when the persona's own start section has nothing on the topic. If the own section has part of the answer, grade 🟡.
2. A page that says it is outdated, for example "applies to versions before 9", does not conflict with newer pages. Grade 🟡 when the current answer is only elsewhere. Two pages that state different facts without such a label are 🔀.
3. A partial answer has at least one step or fact that answers the question as asked. A definition does not answer "How do I...", and code that uses a framework does not answer "What is it?". Without such a step or fact, grade ❌.

The questions and the rubric come from an earlier run on the `refactor/docs-ia` branch, which split the docs into one tab per audience. That structure was not adopted. The first run on `main` is a new baseline. Do not compare its totals with the branch run.

## Scorecard

| Persona | Questions | ✅ | 🟡 | ❌ | 🔀 | Last run |
|---|---|---|---|---|---|---|
| Consultant or end user | 15 | 3 | 8 | 2 | 2 | 2026-11-19 (d5b1abc7f) |
| Sysadmin | 15 | 2 | 8 | 1 | 4 | 2026-11-19 (d5b1abc7f) |
| Plugin developer | 15 | 4 | 5 | 3 | 3 | 2026-11-19 (d5b1abc7f) |
| Integrator | 12 | 0 | 6 | 5 | 1 | 2026-11-19 (d5b1abc7f) |
| Frontend developer | 15 | 3 | 7 | 5 | 0 | 2026-11-19 (d5b1abc7f) |
| Evaluator | 12 | 1 | 4 | 1 | 6 | 2026-11-19 (d5b1abc7f) |
| AI agent | 6 | 3 | 2 | 0 | 1 | 2026-11-19 (d5b1abc7f) |
| **Total** | **90** | **16** | **40** | **17** | **17** | |

## Consultant or end user

Starts at: Basic functional section (`docs/basic-functional/`). Getting Started (`docs/getting-started.md`) is one hop from the sidebar root.

| # | Question | Grade | Where the answer is today |
|---|---|---|---|
| C1 | What is the demo URL and login? | 🔀 | `basic-functional/login.md` gives GardenAdmin/GardenAdmin but no URL. The demo URL is only in `introduction.md` (labelled 12 stable) and `basic-development/introduction.md` (labelled 13 stable) |
| C2 | What is a Tenant, an Organization and "*"? | ✅ | `basic-functional/vocabulary.md` |
| C3 | How do I enter a Sales Order and complete it? | ❌ | No page. Sales Order appears only in passing in `vocabulary.md` and `window-handling.md` |
| C4 | What do Complete, Void, Reverse and Close mean? | 🟡 | Only document action codes in `documentation-standards.md`, and `new-features/v1.0/confirmdocvoidclose.md`. Meanings never explained |
| C5 | How do I create a Product and a Price List? | ❌ | Product is defined in `vocabulary.md`. No page on creating a Product or Price List |
| C6 | How do I create a Business Partner? | ✅ | `basic-functional/business-partner.md`, `getting-started.md` |
| C7 | How do I set up a new company (Initial Client Setup)? | 🟡 | Only `new-features/v2.1/ease-initial-client-setup.md`. `menu-overview.md` says company setup "is not part of this documentation" |
| C8 | How do accounting and posting work? | 🟡 | Terms in `vocabulary.md`. Nothing on posting or opening and closing periods |
| C9 | How do roles and access work? | 🟡 | Role is defined in `vocabulary.md` and `login.md`. No role or access setup |
| C10 | How do I find records (Lookup, Info Windows)? | 🟡 | `window-handling.md`, `getting-started.md`. "See Info Window section below" goes nowhere |
| C11 | How do I run and export a report? | 🟡 | `getting-started.md` "Running a Report" example is garbled. Export is one line in `window-handling.md` |
| C12 | How do I import data from CSV? | 🟡 | One line in `window-handling.md`. Column rules only in `new-features/v1.0/importcsv.md` |
| C13 | How do I set the language or translate? | ✅ | `basic-functional/login.md`, then `translation-localization/translate-the-user-interface.md` |
| C14 | What changed in the latest version? | 🔀 | `new-features/v14/` says "integrated", `release-changelogs/` stops at v13, `introduction.md` calls 13 the dev build |
| C15 | How do I receive and ship goods, and count inventory? | 🟡 | Only `new-features/v1.0/inventory-documents.md` and v13 notes. No receipt, shipment or count page |

## Sysadmin

Starts at: Basic installation section (`docs/basic-installation/`).

| # | Question | Grade | Where the answer is today |
|---|---|---|---|
| S1 | Which Java, database, RAM and CPU do I need? | 🔀 | PostgreSQL minimum: 14 in `install-prerequisites.md`, 11 in `docker.md`, 10 in `installing-from-installers.md`. No RAM or CPU |
| S2 | Which version is stable, and which is in development? | 🔀 | 13 stable in `downloading-installer.md`, 12 stable in `introduction.md`, `12-release` image in `docker.md` |
| S3 | What is the fastest way to try it? | ✅ | `basic-installation/docker.md` (uses `12-release`) |
| S4 | What are the production install steps? | 🟡 | `basic-installation/introduction.md` says production instructions are "a future chapter". Steps exist without production guidance |
| S5 | Where is the configuration, and how do I change the database connection? | 🟡 | `installing-from-installers.md` mentions `idempiereEnv.properties` for silent setup only |
| S6 | How do I run it as a systemd service? | ✅ | `running-idempiere-from-installers.md` (init.d script, no systemd unit) |
| S7 | Which ports does it use, and how do I set up HTTPS and a reverse proxy? | 🟡 | Ports only in the compose YAML of `docker.md`. Proxy is a wiki link in `post-installation.md`. No certificate steps |
| S8 | What are the first login credentials? | 🔀 | `post-installation.md` lists 5 users without passwords. Only `basic-functional/login.md` gives GardenAdmin/GardenAdmin |
| S9 | How do I back up and restore? | 🟡 | `idempiere-upgrade-guide.md` says "full PostgreSQL dump". No commands, no restore |
| S10 | Where are the log files? | ❌ | No page. `docker.md` has only `docker logs` |
| S11 | How do I install a plugin in production? | 🟡 | `update-prd.sh` in the upgrade guide. Extension Manager only in `new-features/v14/extension-management.md` |
| S12 | How do I apply a minor update? | 🔀 | `idempiere-upgrade-guide.md` runs `./update.sh` with no arguments, `post-installation.md` uses a `job/iDempiere11` URL "for 12" plus sign and SyncDB steps |
| S13 | How do I upgrade a major version, for example 12 to 14? | 🟡 | `idempiere-upgrade-guide.md` is generic. No 12 to 13 to 14 path |
| S14 | What breaks when I upgrade? | 🟡 | Only `migration-notes/v13/` and `v14/technical-notes.md`, 3+ hops |
| S15 | How do I monitor, tune memory and harden security? | 🟡 | Security is wiki links in `post-installation.md`. Memory only in `new-features/v11/add-java-options-field-to-setup.md`. No monitoring |

## Plugin developer

Starts at: Basic development section (`docs/basic-development/`).

| # | Question | Grade | Where the answer is today |
|---|---|---|---|
| D1 | What is the Application Dictionary, and how does it relate to my code? | ❌ | No page defines the Application Dictionary. Only used as a menu path |
| D2 | What is the architecture: OSGi, ZK, PO and X_/I_/M classes? | 🟡 | OSGi in `plugin-development-background.md`, model classes in `plugin-modelfactory.md`. ZK never explained |
| D3 | How do I set up the development environment? | 🔀 | Only in `basic-installation/installing-for-development/`. `developing-plugins.md` assumes a working Eclipse setup and does not link it |
| D4 | How do I create my first plugin, run it and debug it? | 🟡 | `developing-plugins.md`, `plugin-running-locally.md`. No debugging |
| D5 | How do I add a column to an existing table and show it in a window? | 🟡 | `creating-windows.md` covers a new table only |
| D6 | When do I use a callout, an event handler, a model validator or a process? | 🟡 | `plugin-eventhandler.md` and `plugin-modelvalidator.md` compare pairs. No page compares all four, processes never |
| D7 | How do I generate model classes? | ✅ | `plugin-development/plugin-modelfactory.md` |
| D8 | How do I run code when a document is completed? | ✅ | `plugin-development/plugin-eventhandler.md` (`DOC_AFTER_COMPLETE`) |
| D9 | How do I add a process with parameters? | ✅ | `plugin-development/plugin-process.md` |
| D10 | How do I add a new window or form? | ✅ | `creating-windows.md`, `plugin-development/plugin-forms.md` |
| D11 | How do I ship Application Dictionary changes, and which entity type do I use? | 🔀 | `U` in `creating-windows.md` and `plugin-modelfactory.md` vs own `AD_EntityType` in `extension-registry-contributing.md`. 2Pack file names differ on 4 pages |
| D12 | How do I build with Maven and install the plugin? | 🔀 | `distributing-plugins.md` (position 3) comes before `plugin-maven-build.md` (position 21), which is pinned to 7.1 |
| D13 | How do I write tests? | ❌ | No page. `how-to-contribute.md` only says "consider adding new unit tests" |
| D14 | Where is the Javadoc or API reference? | ❌ | No Javadoc or API link anywhere |
| D15 | How do I debug a plugin that does not start? | 🟡 | Scattered tips in `plugin-running-locally.md` and others. No `diag`, MANIFEST or log guidance |

## Integrator

Starts at: Basic development section (`docs/basic-development/`). The site has no integration section.

| # | Question | Grade | Where the answer is today |
|---|---|---|---|
| I1 | Which API should I use? | 🟡 | Only release notes: `new-features/v14/soap-web-services-plugin.md`, `migration-notes/v14/technical-notes.md` |
| I2 | How do I install the REST API on a server? | 🔀 | Only in Basic installation: `idempiere-upgrade-guide.md` (`update-prd.sh` example), `post-installation.md` |
| I3 | How do I get a local iDempiere with REST to test against? | 🟡 | No page. Fragments in `docker.md` (no REST) and `new-features/v12/development-with-intellij.md` |
| I4 | How do I log in and pick a tenant, role and organization? | 🟡 | Only an external login link in a table in `translation-localization/how-translation-works.md` |
| I5 | How do I list, filter and page records, for example products with prices? | ❌ | No page on REST queries, filters or paging |
| I6 | How do I create a Sales Order with lines and complete it? | ❌ | No page on creating an order or running a document action over an API |
| I7 | How do I run a report and download the PDF? | ❌ | No page on running a process or report over an API |
| I8 | How do I get notified when an order is completed? | 🟡 | `plugin-eventhandler.md` covers server-side Java only. No webhooks |
| I9 | How do I generate TypeScript types? | ❌ | No hits for OpenAPI, Swagger or TypeScript |
| I10 | How do I configure CORS for a browser app? | ❌ | No hits for CORS |
| I11 | How do I restrict what the API user can see? | 🟡 | `creating-windows.md` (role access for a new window), WebService user in `post-installation.md`. No API permission model |
| I12 | What do table and column names mean, and where is the data model? | 🟡 | `creating-windows.md` naming conventions: "tablename_ID" only. No prefixes or data model |

## Frontend developer

Starts at: Basic development section (`docs/basic-development/`) for both a separate app (H) and the built-in web UI (ZK).

| # | Question | Grade | Where the answer is today |
|---|---|---|---|
| F1 | Should I build a separate frontend or customize the built-in web UI? | ❌ | No page compares a separate frontend with customizing ZK |
| F2 | (H) How do I run a local backend with the REST API for my dev server? | 🟡 | REST only as an install example in `distributing-plugins.md` and `new-features/v12/development-with-intellij.md` |
| F3 | (H) How do I log in from a single-page app and keep the session? | 🟡 | Only the external login link in `translation-localization/how-translation-works.md` |
| F4 | (H) How do I handle CORS or set up a dev proxy? | ❌ | No hits for CORS |
| F5 | (H) How do I generate TypeScript types from OpenAPI? | ❌ | No hits for OpenAPI, Swagger or TypeScript |
| F6 | (H) How do I build screens from window and field metadata? | ❌ | No REST metadata or window endpoint documented |
| F7 | (H) How do I page, sort and filter lists, show translated labels and show a report as PDF? | 🟡 | Translated views in `how-translation-works.md`. Nothing on paging, sorting or PDF |
| F8 | (ZK) What is ZK, and how does a ZK page work? | ❌ | ZK never introduced. `plugin-forms.md` uses `org.zkoss` classes without explaining them |
| F9 | (ZK) How do I change the logo, colors and branding? | 🟡 | `plugin-webui-themes.md` says it applies before iDempiere 9. The current Theme Customization window is only in `new-features/v12/theme-customization.md`. Logo and color keys in `system-configurator.md`, with no how-to |
| F10 | (ZK) How do I add custom CSS or JavaScript? | 🟡 | `plugin-webui-themes.md`. `custom.css.dsp` only in `new-features/v8.2/lightweight-theme-customization.md`. No JavaScript |
| F11 | (ZK) How do I build a custom form? | ✅ | `plugin-development/plugin-forms.md` |
| F12 | (ZK) How do I add a dashboard widget? | ✅ | `plugin-development/plugin-dashboard-panels.md` |
| F13 | (ZK) How do I show a status line or an HTML or Markdown widget? | 🟡 | Only release notes v2.1, v10, v12 |
| F14 | (ZK) How do I create a custom field editor? | ✅ | `plugin-development/plugin-editor-factory.md` |
| F15 | (ZK) Is the web UI responsive? Is there a mobile app? | 🟡 | Only `new-features/v5.1/mobile-compatibility.md` |

## Evaluator

Starts at: Home page, then the sidebar root: About the iDempiere documentation (`docs/introduction.md`).

| # | Question | Grade | Where the answer is today |
|---|---|---|---|
| E1 | What is iDempiere? | ✅ | Home page Get Started, then `introduction.md` |
| E2 | Who uses it, and in which industries? | 🟡 | `introduction.md` says only "commonly used around the world" |
| E3 | Is the project active? | 🟡 | Only `release-changelogs/v13.md` dates. No activity signals in the introduction |
| E4 | What does it cost, and what is the license? | 🔀 | GPLv2 only in `basic-development/contributing-to-core/how-to-contribute.md` and plugin pages. The introduction says "a fraction of proprietary ERP" |
| E5 | Which modules and features does it have? | 🔀 | Module list only in `basic-functional/menu-overview.md` |
| E6 | How does it compare with other ERP systems? | 🟡 | `introduction.md`: "Tier II" only. Compare versions compares iDempiere versions |
| E7 | How extensible is it? | 🔀 | Plugin model only in Basic development. The introduction mentions an ecosystem |
| E8 | How do I try it now? | 🔀 | Same demo URLs labelled 12 and 13 stable in `introduction.md` and `basic-development/introduction.md`. Credentials only in `basic-functional/login.md` |
| E9 | What is the release cadence and support policy? | 🟡 | Only release notes: `release-changelogs/v13.md` says a new release comes "every 1 or 2 weeks". `downloading-installer.md` (Basic installation) says maintenance is on the latest stable release only. No major-release cadence or end of life |
| E10 | What is the tech stack? | 🔀 | Java, PostgreSQL and OSGi only in Basic installation and Basic development |
| E11 | Is there commercial support? Who are the partners? | ❌ | No page on commercial support or partners |
| E12 | What is the roadmap and the latest release? | 🔀 | No roadmap. Stable version 12 vs 13 across pages |

## AI agent

Starts at: `/llms.txt`, then any page and its metadata.

| # | Question | Grade | Where the answer is today |
|---|---|---|---|
| A1 | What is the current stable version, and which Java does it need? | 🔀 | 13 stable in `downloading-installer.md`, 12 stable in `introduction.md`. Java 17 stated firmly only in `migration-notes/v11/technical-notes.md` |
| A2 | What is the recommended way to register an OSGi component? | ✅ | `plugin-development/plugin-eventhandler.md`, `annotations-instead-xml.md` |
| A3 | What is the difference between a callout and an event handler? | ✅ | `plugin-eventhandler.md` comparison table, `plugin-callouts.md` |
| A4 | Which API should a client app use? | 🟡 | Only `new-features/v14/soap-web-services-plugin.md`: REST is "the recommended" approach, with no current page |
| A5 | Can I get a one-line summary of each page from its metadata? | 🟡 | 523 of 525 pages have a description. In `llms.txt` about 220 of 298 are real summaries; 70 are "a New Feature in iDempiere N" |
| A6 | Is there an llms.txt or other machine-readable index? | ✅ | `/llms.txt`, `/llms-full.txt` and per-page Markdown. Not linked from the site or `robots.txt` |

## Known contradictions

| Fact | Conflicting sources |
|---|---|
| Current stable version | `introduction.md` says 12 stable and 13 dev, `basic-development/introduction.md` says 13 stable and 14 dev for the same demo URLs. `downloading-installer.md` says 13 is stable. `docker.md` uses `12-release`. `post-installation.md` calls master the 13 development build |
| Is v14 released? | `new-features/v14/_category_.json` says "Features integrated in iDempiere v14", `migration-notes/v14/technical-notes.md` says it "has not been released yet", `release-changelogs/` has no v14. The `extension-registry-*` pages say "iDempiere 14 and later" without saying it is unreleased |
| Minimum PostgreSQL | `install-prerequisites.md` and `install-development-prerequisites.md` say 14, `docker.md` says 11 (example 16), `installing-from-installers.md` says 10, `migration-notes/v13/technical-notes.md` and `platform-requirements/13.yml` say 13 (11 and 12 with pgcrypto) |
| Update command and steps | `idempiere-upgrade-guide.md` runs `./update.sh` with no arguments and no sign or SyncDB step. `post-installation.md` runs `update.sh` with a `job/iDempiere11` URL labelled "for 12", then sign and `RUN_SyncDB.sh` |
| Default users | `post-installation.md` lists 5 users without passwords. `basic-functional/login.md` gives only GardenAdmin and GardenUser |
| Silent setup script name | `installing-from-installers.md` says `silentsetup-alt.sh` in the command and `silent-setup-alt.sh` in the note |
| Entity type for plugin dictionary content | `creating-windows.md`, `plugin-modelfactory.md` and `plugin-editor-factory.md` use `U`. `extension-registry-contributing.md` and `extension-registry-worked-example.md` say to register your own `AD_EntityType` |
| 2Pack file naming | `plugin-running-locally.md`: `2Pack.zip`. `what-is-2pack.md`: `2Pack_1.0.0_MyPlugin.zip`. `packin-packout-guide.md`: `2Pack_<Name>_<version>.zip`. `automatic-external-packin.md` and the extension registry pages: `2Pack_<version>.zip` |
| Activator for automatic pack-in | `developing-plugins.md` says to disable "Generate an activator", `plugin-running-locally.md` recommends `Incremental2PackActivator`, `plugin-development-background.md` and `packin-packout-guide.md` use `AdempiereActivator`. `what-is-2pack.md` and `automatic-external-packin.md` describe `Incremental2PackActivator` differently |
| Custom table prefix | `plugin-modelfactory.md` says "3-letter prefix" with the example `CUST_`. `new-features/v1.0/idempiere-workshop-2014.md` says three or more letters, using the entity type. `creating-windows.md` uses no prefix (`my_customtable`) |
| Plug-in Java execution environment | `plugin-webui-themes.md` says JavaSE-11, `developing-plugins.md` says JavaSE-17 or later |
| Default web UI theme | `system-configurator.md` and `plugin-webui-themes.md` use `default`, `migration-notes/v12/functional-notes.md` says `iceblue_c` since v12 |
| SOAP web services | `post-installation.md` says to publish `/ADInterface` for SOAP, the v14 pages say SOAP left core and needs a plugin. `extension-registry-local-testing.md` lists `org.idempiere.webservices` as a core extension, the v14 pages name `org.idempiere.webservice` |
| Canonical REST documentation | `new-features/v11/json-field-type.md` links the wiki, `new-features/v14/soap-web-services-plugin.md` links the GitHub repository, `how-translation-works.md` links bxservice.github.io/idempiere-rest-docs |
| Name of the setup process | `new-features/v2.1/ease-initial-client-setup.md`: "Initial Client Setup". `roll-out-a-language.md` and `release-changelogs/v11.md`: "Initial Tenant Setup" |
| Recent Items | `getting-started.md`: records you created or updated. `window-handling.md`: records recently modified by the user |
| Business Partner required fields | `business-partner.md` says "all fields are required" and lists two essential fields on the same page |

## Other findings

Problems seen during a run that no question covers.

- Navigation:
  - The home page cards (Basic, Configuration, Production) have no links. Only "Get Started" enters the docs.
  - `getting-started.md` (position 15) starts with "Once logged in", but login is explained in Basic functional (position 70) and not linked.
  - Duplicate `sidebar_position`: `docker.md` and `idempiere-upgrade-guide.md` (2), `annotations-instead-xml.md` and `plugin-process.md` (4), `plugin-eventhandler.md` and `plugin-modelfactory.md` (6). `creating-windows.md` has none, so it sorts last.
  - `plugin-development-background.md` (position 10) explains concepts that pages 1 to 3 already use.
  - `basic-development/introduction.md` and `introduction.md` repeat the same text with different versions. Neither gives a learning path.
  - `basic-functional/introduction.md` links only to the vocabulary page.
- Broken or dangling references:
  - `getting-started.md`: "See Info Window section below" (no such section), "See Activities Widget" (no link), and a promise of weekly-reviewed comments at the bottom of the page.
  - `plugin-eventhandler.md` points to an annotations section that does not exist, and its "iDempiere 9 Event Annotations" link goes to the process factory page.
  - Prerequisite links are titled "Developing Plug-Ins Without Affecting the Trunk", the page is "...the Core".
- Outdated pages:
  - `plugin-webui-themes.md` is pre-9 (Buckminster, JavaSE-11, `theme/default`).
  - `plugin-maven-build.md` targets 7.1.
  - `fast-linux-dev-setup.md` uses `release-10`.
  - `docker.md` uses `--link` and the obsolete compose `version:` key, and `docker run` has no volume.
  - `install-prerequisites.md` uses `apt-key add`, mentions md5 while the config shows scram-sha-256, and gives `apt install` for CentOS.
  - The production download points to `daily-server` builds, not release installers.
- Page quality in Basic functional:
  - `business-partner.md`: an empty `###` heading followed by `## Introduction`, broken bold, the placeholder "This part can be further completed".
  - `window-handling.md`: an empty item 17, "still open work", an unclosed parenthesis in a heading.
  - `getting-started.md`: the "Running a Report" example opens Business Partner instead of a report.
- REST and integration:
  - No integration section and no REST landing page. REST appears only in passing on about 8 pages.
  - The REST install source in `idempiere-upgrade-guide.md` is a mutable Jenkins `/ws/` path, which `extension-registry-contributing.md` itself warns against.
- `system-configurator.md` has a visible TODO about the old Swing `AMenu` class, and the `ZK_LOGO_*` and `ZK_THEME` references point to SourceForge.
- `llms.txt`:
  - It is one flat list of 298 links. 203 of them (68%) are `new-features/` pages, and about 70 have the description "X: a New Feature in iDempiere N".
  - It states no current version, and nothing marks pages as current or historical.
  - No page, HTML `<link>`, `robots.txt` or sitemap points to it.
- Metadata: only 33 pages have `last_reviewed`. The pages that state the stable version have neither `applies_to` nor `last_reviewed`.
- `basic-installation/introduction.md` promises production instructions in "a future chapter" and mentions an Ubuntu 24.04 installation script without a link.
- `platform-requirements/12.yml` and `14.yml` have no PostgreSQL entry.

## Proposed questions

New questions suggested by reviewers. Move a question into its persona table once agreed.

The questions below were proposed during runs on the `refactor/docs-ia` branch, so the "Why" column cites that branch's paths. Check each against `main` before adding it.

To do: check the question list against real community questions (forums, mailing list, Mattermost) from the CloudEmpiere knowledge hub, once that source is available.

| Persona | Proposed question | Why |
|---|---|---|
| Sysadmin | Is it safe to expose the Docker Compose stack as shown, and which ports must stay closed? | The Compose example publishes the database and OSGi console ports |
| Sysadmin | How do I install the REST API or SOAP plugin on a server? | SOAP leaves core in v14 and REST is a plugin, but the Install tab covers neither end to end |
| Sysadmin | How do I set up outgoing email for the server? | Common first production task, not covered in the Install tab |
| Consultant | How do I enter a Purchase Order and match it to the vendor invoice? | Core buy-side flow for a distributor |
| Consultant | How do I create and send a customer Invoice and record the Payment? | Completes the order-to-cash demo |
| Consultant | How do I set up a Warehouse and Locators? | Needed before receiving or shipping |
| Consultant | Which Document Types exist and how do they change a Sales Order? | Chosen for every customer flow |
| Consultant | How do I set up Taxes for Products? | Orders and invoices need it |
| Consultant | Which demo user and role should I use? | Guide shows 2 users, `post-installation.md` lists 5 |
| Consultant | How do I reset demo data or create my own demo tenant? | Needed to prepare a customer demo |
| Consultant | Where do I find help for a specific window or field? | The Guide is thin |
| Plugin developer | How do I register my own entity type and table prefix? | Pages disagree (`U` vs own type) |
| Plugin developer | Should I ship dictionary changes as migration scripts or as a 2Pack? | Migration scripts covered for core only |
| Plugin developer | How do I update my plugin for a new major version? | Removed-API lists only in the Install tab |
| Plugin developer | How do I use transactions, the Query API and the context correctly? | Every example uses them unexplained |
| Plugin developer | How do I keep my plugin multi-tenant safe? | No page explains System vs tenant data |
| Plugin developer | How do I add messages and translations to my plugin? | `@Ok@` and `@Success@` unexplained |
| Plugin developer | How do I set up IntelliJ? | Only in `release-notes/v12` |
| Plugin developer | How do I add a Jasper report or print format to my plugin? | Listed as a plugin type, not covered |
| Integrator | Where is the REST API on my server: base URL, port, HTTPS? | Every first request needs it |
| Integrator | How does a backend authenticate without a user login? | Normal pattern for sync jobs |
| Integrator | How do I fetch only records changed since my last sync? | Core of incremental sync |
| Integrator | How do I match iDempiere records to my shop's IDs? | Idempotent sync needs a stable key |
| Integrator | How do I read stock on hand per product and warehouse? | E-shops need stock |
| Integrator | What do REST error responses look like? | Needed for retries |
| Integrator | Which REST plugin version works with my iDempiere version? | Open TODO in `rest-api.md` |
| Integrator | How do I receive orders through an inbound webhook? | Mentioned, no flow |
| Frontend developer | (H) How do I show product images and upload files? | Only an external link |
| Frontend developer | (H) How do I handle 401 responses and token refresh in a single-page app? | Error format not described |
| Frontend developer | (H) How do I serve my app on the same origin behind a reverse proxy? | Usual alternative to CORS |
| Frontend developer | (ZK) How do I add a toolbar button to an existing window? | Common customization |
| Frontend developer | (ZK) How do I translate labels in a custom form or panel? | Tutorials skip it |
| Frontend developer | (ZK) How do I see CSS or ZUL changes without a restart? | Fast iteration |
| Evaluator | Which countries, localizations and languages are supported? | Often rules an ERP in or out |
| Evaluator | What hardware and hosting does it need for N users? | "Runs on a small server" is not quantified |
| Evaluator | Can I migrate data from my current system? | Decides switching cost |
| Evaluator | Who governs the project and maintains the core? | Long-term reliability |
| Evaluator | What about SSO, audit and GDPR? | Common procurement checklist items |
| Evaluator | Does one instance support multi-company, multi-currency and multi-language? | Core fit criteria |
| AI agent | What are the Java, ZK, Jetty and PostgreSQL requirements for version N? | Data exists only in `platform-requirements/` |
| AI agent | Which iDempiere versions does the REST plugin support? | Open TODO |
| AI agent | When was this page last updated, or which version does it apply to? | No freshness metadata |
| AI agent | Which Docker image tag matches the current stable release? | Docker page pins 12 |
| Sysadmin | How do I change the web session timeout? | `ZK_SESSION_TIMEOUT_IN_SECONDS` is only in the Develop tab and release notes |
| Sysadmin | How do I set the password policy and account lockout? | `USER_LOCKING_*` and password hash keys are only in the Develop tab |
| Sysadmin | How do I run heavy reports on a read replica? | Only in release notes v6.2 and the Develop reference |
| Sysadmin | How do I apply 2Packs automatically at server start? | `AUTOMATIC_PACKIN_FOLDERS` is only in release notes v5.1 and the Develop reference |
| Sysadmin | Where do I change global settings, and which System Configurator keys matter for a server? | The reference is not linked from the Install tab |
| Consultant | How do I change a system-wide or tenant setting in the System Configurator? | The reference is only in the Develop tab |
| Consultant | How do I change the session timeout or turn on auto-save for my users? | Common admin requests, keys only in Develop and release notes |
| Plugin developer | How do I read a SysConfig value in my plugin and ship a default key with it? | The reference shows `MSysConfig.getValue` but not levels or 2Pack packaging |
| Plugin developer | Which SysConfig keys affect 2Pack and plugin start-up? | `2PACK_COMMIT_DDL` and `AUTOMATIC_PACKIN_*` are not linked from the 2Pack pages |
| Integrator | Which SysConfig keys control the REST API (token lifetime, webhooks, access control), and where do I set them? | `rest-api.md` names `REST_*` keys, the reference does not list them |
| Frontend developer | (ZK) Which System Configurator keys change the web UI, and do they apply per tenant? | Logo, header color, paging and mobile keys are listed only under Package and ship |
| Frontend developer | (ZK) How do I make test and production servers look different? | `ZK_DESKTOP_HEADER_BACKGROUND_COLOR` and `ZK_DESKTOP_HEADER_MESSAGE_VALUE` appear only in the reference |
| Evaluator | How are security vulnerabilities reported, fixed and disclosed? | Answered in `develop/contribute/how-to-report-a-vulnerability.md`, Develop tab only |
| Evaluator | Where can I see what changed recently in the software and in the docs? | Release notes, Compare versions and `/updates` are navbar-only |
| AI agent | What does SysConfig key X do, and what is its default and level? | The reference has an anchor per key, filed under Package and ship |
| AI agent | Which documentation pages changed since date D? | `/updates` serves people only, there is no machine-readable feed |
| Consultant | How do I enter a Purchase Order and a vendor invoice? | Procure-to-pay demo flow |
| Consultant | How do I record a customer payment and allocate it to an invoice? | Completes order to cash |
| Consultant | How do I print or email a document and change its print format? | Common demo request |
| Consultant | How do I generate shipments and invoices from open orders in batch? | Daily task in distribution |
| Consultant | How do I start a clean tenant for a customer demo, or copy GardenWorld settings? | First step of every demo |
| Sysadmin | How do I start and stop the server, and check that it runs? | `post-installation.md` gives no commands |
| Sysadmin | Which installer build and `update.sh` URL do I use for each version line? | Daily builds and a `iDempiere11` job URL are the only examples |
| Sysadmin | How do I set up a staging copy of production? | Scheduler and mail must be off on a copy |
| Sysadmin | How do I roll back a failed update? | No page covers it |
| Sysadmin | How do I run iDempiere with Docker in production (volumes, secrets, tag, upgrade)? | `docker.md` is a demo setup |
| Sysadmin | Which PostgreSQL version goes with each iDempiere version, and how do I upgrade it? | Four different minimums today |
| Sysadmin | What do the server processes do, and how do I enable them in a cluster? | Scheduler, accounting and request processors are not explained |
| Plugin developer | Where do my plugin's model classes go, and how does core find them? | Model factory and `service.ranking` are not explained together |
| Plugin developer | How do I add a custom column to a core table and use it from code? | The v14 generator is only in `new-features/v14/model-generator-custom-columns.md` |
| Plugin developer | Which iDempiere and Java version does each tutorial apply to? | Several pages are outdated without a notice |
| Plugin developer | How do I ship messages and translations with my plugin? | Not covered in Basic development |
| Plugin developer | How do I register a callout, process or form with annotations, and is the factory approach still current? | `plugin-tax-provider-factory.md` and `plugin-doc-factory.md` teach only XML |
| Integrator | Where is the official REST documentation, and which iDempiere versions does each REST release support? | Three pages link three different targets |
| Integrator | Is REST installed with the Extension Manager or `update-prd.sh`, and which source URL is stable? | Only a mutable Jenkins path is given |
| Integrator | How do I authenticate a machine client (token lifetime, refresh, API user and role)? | Login is only an external link |
| Integrator | Why don't callouts run for records created through REST? | Only a side note in `plugin-callouts.md` |
| Integrator | How do I upsert records without duplicates (external ID or UUID)? | Core of product sync |
| Frontend developer | (H) How do I upload or download attachments and images over REST? | Common for shop frontends |
| Frontend developer | (ZK) How do I style a single field (field style, sclass)? | Not covered |
| Frontend developer | (ZK) How do I keep a custom theme working after an upgrade? | Theme paths changed in 8.2 and 12 |
| Evaluator | What are the demo credentials, and what does GardenWorld show? | Credentials are only in Basic functional |
| Evaluator | Which countries and localizations are supported? | Not covered |
| Evaluator | Who governs the project, and how are decisions made? | No governance page |
| Evaluator | Is there a REST API for integrations? | Only in release notes |
| AI agent | Which Docker image tag matches the current stable release? | `docker.md` uses `12-release` |
| AI agent | Does `llms.txt` say which pages are current and which version each applies to? | It is one flat list |
| AI agent | Can an agent find `llms.txt` from the site itself? | Not linked anywhere |

## Run log

| Date | Commit | Personas | Grade changes |
|---|---|---|---|
| 2026-11-19 | d5b1abc7f (main), checklist uncommitted, branch chore/persona-review | All | First run on `main`, new baseline: 16 ✅, 38 🟡, 17 ❌, 19 🔀. Start points are sidebar sections, not the tabs of the earlier `refactor/docs-ia` runs, so those totals are not comparable |
| 2026-11-19 | d5b1abc7f (main), second run with `.codemap/DOCMAP.md`, branch chore/persona-review | All | Consistency check on the same commit: 82 of 90 grades matched (35 of 42 for the three reviewers that graded blind). Three rubric clarifications added (see Grades). Total now 16 ✅, 40 🟡, 17 ❌, 17 🔀 |
| | | | E9 🔀 → 🟡: rubric row "only in release notes" (the cadence is in `release-changelogs/v13.md`, which the first run missed) |
| | | | F9 🔀 → 🟡: clarification 2, a page labelled as outdated is not a conflict (`plugin-webui-themes.md` says it applies before iDempiere 9) |
| | | | Checked and kept under the clarifications: C5 ❌ and F8 ❌ (rule 3), C7 🟡, C14 🔀, C15 🟡 (rule 3: one fact in release notes), S11 🟡 (rule 1) |
