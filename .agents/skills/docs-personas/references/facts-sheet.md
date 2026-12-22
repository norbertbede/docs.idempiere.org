# Facts to confirm, November 2026

The docs state some basic facts differently on different pages. A reader cannot tell which value is right, so the persona test grades those questions 🔀. This sheet lists each fact, every value the pages state, and where. A maintainer fills in the confirmed value. After that, we write the value in one place and the other pages link to it.

- Source: `main` at `d5b1abc7f`, 2026-11-19. Line numbers refer to that commit.
- Collected with the docs map (`.codemap/DOCMAP.md`, facts index) and checked by hand.
- Release notes (`new-features/`, `release-changelogs/`, `migration-notes/`) describe history and are listed only where they state a current fact.
- Proposed home for version facts: `platform-requirements/*.yml`, which feeds the Compare versions page. Today only `13.yml` has a PostgreSQL entry.

## Scorecard

Persona test on `main` at `d5b1abc7f`, 90 reader questions. Details in [persona-review.md](./archive/2026-11/persona-review.md) and [question-checklist.md](./question-checklist.md).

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

Each row counts one persona's questions by grade: ✅ answered within 2 clicks, 🟡 partial or hard to find, ❌ not answered, 🔀 two pages disagree or the answer is in the wrong section. The facts on this sheet cause most of the 🔀. [persona-review.md](./archive/2026-11/persona-review.md#scorecard) explains the grades in full.

### Questions these facts affect

13 questions depend on the facts below. 11 of them are 🔀 today. Confirming a fact removes the conflict. Some questions also need the answer moved to the reader's section before they can reach ✅.

| Question | Today | Facts | Also needed after confirmation |
|---|---|---|---|
| C1 What is the demo URL and login? | 🔀 | 1, 8 | Demo URL and login on one Basic functional page |
| C14 What changed in the latest version? | 🔀 | 1, 2 | Nothing more |
| S1 Which Java, database, RAM and CPU do I need? | 🔀 | 3, 4, 5 | RAM and CPU sizing, not in any fact here |
| S2 Which version is stable, and which is in development? | 🔀 | 1, 6 | Nothing more |
| S3 What is the fastest way to try it? | ✅ | 6 | Keeps ✅. The Docker tag should match the stable version |
| S8 What are the first login credentials? | 🔀 | 8 | The answer in Basic installation, not only in Basic functional |
| S12 How do I apply a minor update? | 🔀 | 7 | Nothing more |
| D11 How do I ship Application Dictionary changes, and which entity type do I use? | 🔀 | 10, 11 | Nothing more |
| E8 How do I try it now? | 🔀 | 1, 8 | Login on the introduction or one click from it |
| E9 What is the release cadence and support policy? | 🟡 | 9 | The policy outside release notes |
| E10 What is the tech stack? | 🔀 | 3, 4, 5 | A short stack summary on the introduction |
| E12 What is the roadmap and the latest release? | 🔀 | 1, 2, 9 | A roadmap, or a link to one |
| A1 What is the current stable version, and which Java does it need? | 🔀 | 1, 5 | Nothing more |

## How to fill in

For each fact, write the confirmed value on the "Confirmed value" line. If a value depends on the version line, give one per line (12, 13, 14). Leave a note if a page should keep a different value on purpose, for example an old example kept for history.

## 1. Current stable and development version

Questions it affects: C1, C14, S2, E8, E12, A1.

| What the page says | Page |
|---|---|
| 12 "Kudos" is stable, 13 is the dev build (demo.globalqss.com and test.idempiere.org) | `docs/introduction.md:31-33` |
| 13 "Orion" is stable, 14 is the dev build (same URLs) | `docs/basic-development/introduction.md:24-26` |
| "iDempiere version 13 is maintained and stable" | `docs/basic-installation/installing-for-execution/downloading-installer.md:8` |
| The development version is "a.k.a 14" | `docs/basic-installation/installing-for-development/manual-install/download-the-code.md:33` |
| The update URL "is for 12", master is "a.k.a 13 Development Build" | `docs/basic-installation/installing-for-execution/post-installation.md:37` |
| The Docker example uses `idempiereofficial/idempiere:12-release` | `docs/basic-installation/docker.md:24,41` |

Confirmed value:

- Stable version and name:
- Development version:
- Version on demo.globalqss.com:
- Version on test.idempiere.org:

## 2. Is iDempiere 14 released?

Questions it affects: C14, E12.

| What the page says | Page |
|---|---|
| "Features integrated in iDempiere v14" | `docs/new-features/v14/_category_.json:8` |
| "Migration notes for upgrading to iDempiere 14 (unreleased, master)" | `docs/migration-notes/v14/_category_.json:8` |
| "iDempiere 14 has not been released yet. It is currently known as master" | `docs/migration-notes/v14/technical-notes.md:11` |
| The Extension Registry "applies to iDempiere 14 and later", without saying 14 is unreleased | `docs/basic-development/plugin-development/extension-registry-contributing.md:10` and two more extension registry pages |
| `release-changelogs/` has no v14 page | `docs/release-changelogs/` |

Confirmed value:

- v14 status (released on date, or unreleased):
- Wording for the `new-features/v14` category:

## 3. Minimum and recommended PostgreSQL

Questions it affects: S1, E10.

| What the page says | Page |
|---|---|
| PostgreSQL 17 used, "PostgreSQL 14 and later" supported | `docs/basic-installation/installing-for-execution/install-prerequisites.md:13,24` |
| PostgreSQL 17 used, the same "14 and later" sentence | `docs/basic-installation/installing-for-development/manual-install/install-development-prerequisites.md:13,38` |
| "any postgres version >= 11", the example uses `postgres:16` | `docs/basic-installation/docker.md:17,20,53` |
| Database import works for "postgresql (>=10)" | `docs/basic-installation/installing-for-execution/installing-from-installers.md:138` |
| "13 or newer (11 and 12 need the pgcrypto extension)" for version 13 | `platform-requirements/13.yml`, from `docs/migration-notes/v13/technical-notes.md` |
| No PostgreSQL entry | `platform-requirements/12.yml`, `platform-requirements/14.yml` |

Confirmed value:

- Minimum PostgreSQL for 12:
- Minimum PostgreSQL for 13:
- Minimum PostgreSQL for 14:
- Recommended PostgreSQL for a new installation:

## 4. Oracle

Questions it affects: S1, E10.

| What the page says | Page |
|---|---|
| "Oracle 23ai and later" | `docs/basic-installation/installing-for-execution/install-prerequisites.md:24`, `install-development-prerequisites.md:38` |
| Database import works for "oracle (>=12c)" | `docs/basic-installation/installing-for-execution/installing-from-installers.md:138` |

Confirmed value:

- Minimum Oracle version per version line:

## 5. Java

Questions it affects: S1, A1, E10.

| What the page says | Page |
|---|---|
| Java 17 for 12, 13 and 14 | `platform-requirements/12.yml`, `13.yml`, `14.yml` (from each line's `pom.xml`) |
| "The examples on this guide are using the following versions: ... OpenJDK 17", no requirement stated | `docs/basic-installation/installing-for-execution/install-prerequisites.md:11-14` |
| Heading "Java 17 required" for release-11, the only firm statement in prose | `docs/migration-notes/v11/technical-notes.md:10-12` |
| Plug-in execution environment `JavaSE-11` | `docs/basic-development/plugin-development/plugin-webui-themes.md:36` (page labelled as before iDempiere 9) |
| Plug-in execution environment "JavaSE-17 or later" | `docs/basic-development/plugin-development/developing-plugins.md:48` |

The version data agree. The gap is that no prose page states the requirement.

Confirmed value:

- Java required for 12, 13 and 14:
- Is a newer Java (for example 21) supported?

## 6. Docker image tag

Questions it affects: S2, S3.

| What the page says | Page |
|---|---|
| `idempiereofficial/idempiere:12-release` in both the `docker run` and the compose examples | `docs/basic-installation/docker.md:24,41` |

Confirmed value:

- Tag for the stable version:
- Tag for the development version:

## 7. How to apply a minor update

Questions it affects: S12.

| What the page says | Page |
|---|---|
| `./update.sh` with no arguments, then plug-ins and Post Migration Helper. No sign or SyncDB step in this section | `docs/basic-installation/idempiere-upgrade-guide.md:98-106` |
| `bash update.sh https://jenkins.idempiere.org/job/iDempiere11/ws/...`, labelled "this URL is for 12", then `sign-database-build-alt.sh`, then `RUN_SyncDB.sh` | `docs/basic-installation/installing-for-execution/post-installation.md:34-42` |
| `RUN_SyncDB.sh` after an upgrade, repeated until it finishes without errors | `docs/basic-installation/idempiere-upgrade-guide.md:229-236` |

Confirmed value:

- Command for the stable version, with its repository URL:
- Command for the development version:
- Required steps after `update.sh` (sign, SyncDB, other):

## 8. Default users and passwords

Questions it affects: S8, C1, E8.

| What the page says | Page |
|---|---|
| 5 default users: SuperUser, System, GardenAdmin, GardenUser, WebService. No passwords given | `docs/basic-installation/installing-for-execution/post-installation.md:21` |
| GardenAdmin with password GardenAdmin, GardenUser with password GardenUser | `docs/basic-functional/login.md:30-31` |

Confirmed value:

- Default passwords to document, or a statement that they must not be published:
- Demo server login, if different:

## 9. Release cadence and maintenance policy

Questions it affects: E9, E12.

| What the page says | Page |
|---|---|
| "iDempiere has maintenance updates just on the latest stable release" | `docs/basic-installation/installing-for-execution/downloading-installer.md:44` |
| "A new release is prepared approximately every 1 or 2 weeks" | `docs/release-changelogs/v12.md:15`, `docs/release-changelogs/v13.md:15` |

No page gives the cadence of major versions, how long a version is maintained, or a roadmap.

Confirmed value:

- Major release cadence:
- How long a stable version gets maintenance releases:
- Where the roadmap is, if there is one:

## 10. Entity type for plugin dictionary records

Questions it affects: D11.

| What the page says | Page |
|---|---|
| "Your custom entity type (e.g., U for User customization)" | `docs/basic-development/creating-windows.md:26` |
| Entity type `U` (User maintained) | `docs/basic-development/plugin-development/plugin-modelfactory.md:232` |
| Entity type "User Maintained" | `docs/basic-development/plugin-development/plugin-editor-factory.md:36` |
| "Register your own `AD_EntityType` and use it for every record" | `docs/basic-development/plugin-development/extension-registry-contributing.md:268,336` |

Confirmed value:

- Rule for plugins (own entity type, `U`, or depends on the case):

## 11. 2Pack file name

Questions it affects: D11.

| What the page says | Page |
|---|---|
| `2Pack.zip` | `docs/basic-development/2pack/packin-packout-guide.md:71,111`, `docs/basic-development/2pack/automatic-external-packin.md:15` |
| `2Pack_<Name>_<version>.zip`, for example `2Pack_Tables_1.0.0.zip` | `docs/basic-development/2pack/packin-packout-guide.md:127-133` |
| `2Pack_1.0.0_Tables.zip` | `docs/basic-development/2pack/packin-packout-guide.md:140` |
| `2Pack_1.0.0_MyPlugin.zip` | `docs/basic-development/2pack/what-is-2pack.md:90` |
| `2Pack_[version].zip` | `docs/basic-development/2pack/automatic-external-packin.md:16-17` |
| `META-INF/2Pack_<version>.zip` | `docs/basic-development/plugin-development/extension-registry-contributing.md:267,336`, `extension-registry-local-testing.md:142` |

Each page may describe a different activator, so some names may be correct for their context.

Confirmed value:

- Name per activator (`AdempiereActivator`, `Incremental2PackActivator`, `Version2PackActivator`):
- Name to recommend for new plugins:

## After confirmation

1. Write the version facts (1 to 6) into `platform-requirements/*.yml`, with a source for each.
2. Change the pages listed above to state the confirmed value once, or to link to the Compare versions page.
3. Run the persona test again. The questions listed under each fact are the ones expected to move.
