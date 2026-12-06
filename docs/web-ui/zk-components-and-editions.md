---
sidebar_position: 3
description: Which ZK version and edition the iDempiere web client uses, how core wraps ZK components, and what commercial ZK editions would add.
tags: [development, technical, architecture]
applies_to: ">=14"
last_reviewed: 2026-11-30
---
# ZK components and editions

The iDempiere web client is built on the [ZK framework](https://docs.zkoss.org/). This page explains which ZK version and edition iDempiere ships, how core wraps ZK components, and what the commercial ZK editions offer that the bundled edition does not. It is for developers who build plugins or forms. Applies to iDempiere 14 (`master`).

## ZK version and edition in core

iDempiere 14 ships ZK 10.3.0.1 Community Edition (CE):

- `org.idempiere.parent/pom.xml` sets `<zk.version>10.3.0.1</zk.version>`.
- `org.idempiere.p2.targetplatform/base.target` takes the units `zcommon`, `zel`, `zhtml`, `zk`, `zkbind`, `zkplus`, `zkwebfragment`, `zul`, `zweb` and `zweb-dsp`, all at version 10.3.0.1, from the p2 repository `https://idempiere.github.io/binary.file/p2.zk/10.3.0.1`.
- The target platform, the feature `org.adempiere.ui.zk-feature` and the `Require-Bundle` list of `org.adempiere.ui.zk` contain no `zkex` or `zkmax` bundle. In the ZK binary distribution, `zkex.jar` ships only with PE and EE, and `zkmax.jar` only with EE ([ZK binary distribution](https://docs.zkoss.org/zk_installation_guide/the_content_of_zk_binary_distribution)).
- `org.adempiere.ui.zk/WEB-INF/zk.xml` sets the ZK theme with the library property `org.zkoss.theme.preferred` to `breeze`. The `breeze` and `iceblue_c` theme jars are embedded in `org.idempiere.zk.extra`.

The ZK documentation also states that iDempiere uses ZK CE by default ([iDempiere integration](https://docs.zkoss.org/zk_dev_ref/integration/idempiere)).

Core already works around two features that ZK reserves for EE:

- Server push. A comment in `zk.xml` marks `CometServerPush` as "enterprise edition only". iDempiere uses its own `org.idempiere.ui.zk.DelegatingServerPush` (websocket or Atmosphere).
- Frozen columns on mobile. `GridView.setupColumns()` adds a `Frozen` only on desktop browsers, with the comment that the working "smooth scrolling frozen" is a ZK EE only feature.

## How iDempiere wraps ZK

Window code in iDempiere rarely uses `org.zkoss.zul` classes directly. It uses the classes in `org.adempiere.webui.component` (bundle `org.adempiere.ui.zk`), which the package documentation describes as "Custom Zk components for iDempiere". Most of them extend the ZK class of the same name and add iDempiere defaults, such as style classes, masking support (`ISupportMask`) or event handling. Others are composites built from several ZK components, for example a text box with a button. Code that uses the wrappers gets the same look and behaviour as the rest of the client. Field editors (`WEditor` subclasses in `org.adempiere.webui.editor`) are built on these wrappers. See [How fields work](./design-system-draft/principles#how-fields-work).

| iDempiere class | Extends | ZK reference |
| --- | --- | --- |
| `Window` | `org.zkoss.zul.Window` | [Window](https://docs.zkoss.org/zk_component_ref/window) |
| `Button` | `org.zkoss.zul.Button` | [Button](https://docs.zkoss.org/zk_component_ref/button) |
| `Label` | `org.zkoss.zul.Label` | [Label](https://docs.zkoss.org/zk_component_ref/label) |
| `Textbox` | `org.zkoss.zul.Textbox` | [Textbox](https://docs.zkoss.org/zk_component_ref/textbox) |
| `Combobox` | `org.zkoss.zul.Combobox` | [Combobox](https://docs.zkoss.org/zk_component_ref/combobox) |
| `Checkbox` | `org.zkoss.zul.Checkbox` | [Checkbox](https://docs.zkoss.org/zk_component_ref/checkbox) |
| `Bandbox` | `org.zkoss.zul.Bandbox` | [Bandbox](https://docs.zkoss.org/zk_component_ref/bandbox) |
| `Listbox`, `ListItem` | `org.zkoss.zul.Listbox`, `org.zkoss.zul.Listitem` | [Listbox](https://docs.zkoss.org/zk_component_ref/listbox), [Listitem](https://docs.zkoss.org/zk_component_ref/listitem) |
| `Grid`, `Rows`, `Row` | `org.zkoss.zul.Grid`, `Rows`, `Row` | [Grid](https://docs.zkoss.org/zk_component_ref/grid) |
| `Tabbox`, `Tab`, `Tabpanel` | `org.zkoss.zul.Tabbox`, `Tab`, `Tabpanel` | [Tabbox](https://docs.zkoss.org/zk_component_ref/tabbox), [Tab](https://docs.zkoss.org/zk_component_ref/tab), [Tabpanel](https://docs.zkoss.org/zk_component_ref/tabpanel) |
| `Datebox` | `org.zkoss.zul.Datebox` | [Datebox](https://docs.zkoss.org/zk_component_ref/datebox) |
| `Timebox` | `org.zkoss.zul.Timebox` | [Timebox](https://docs.zkoss.org/zk_component_ref/timebox) |
| `DatetimeBox` | iDempiere `Panel`, a composite of `Datebox` and `Timebox` | [Datebox](https://docs.zkoss.org/zk_component_ref/datebox) |
| `NumberBox` | `org.zkoss.zul.Div`, a composite of `org.zkoss.zul.Decimalbox` and a calculator button | [Decimalbox](https://docs.zkoss.org/zk_component_ref/decimalbox) |
| `Searchbox` | iDempiere `EditorBox` (a `Div` with a `Textbox` and a `Button`) | [Div](https://docs.zkoss.org/zk_component_ref/div) |
| `Borderlayout` | `org.zkoss.zul.Borderlayout` | [Borderlayout](https://docs.zkoss.org/zk_component_ref/borderlayout) |
| `Messagebox` | iDempiere `Window`, not `org.zkoss.zul.Messagebox` | [Messagebox](https://docs.zkoss.org/zk_component_ref/messagebox) (for comparison) |
| `Menupopup` | `org.zkoss.zul.Menupopup` | [Menupopup](https://docs.zkoss.org/zk_component_ref/menupopup) |
| `Panel` | `org.zkoss.zul.Div`, not `org.zkoss.zul.Panel` | [Div](https://docs.zkoss.org/zk_component_ref/div) |
| `ToolBar`, `ToolBarButton` | `org.zkoss.zul.Toolbar`, `org.zkoss.zul.Toolbarbutton` | [Toolbar](https://docs.zkoss.org/zk_component_ref/toolbar), [Toolbarbutton](https://docs.zkoss.org/zk_component_ref/toolbarbutton) |
| `org.zkoss.addon.chosenbox.Chosenbox` | `HtmlBasedComponent` (source copy inside `org.adempiere.ui.zk`) | [Chosenbox](https://docs.zkoss.org/zk_component_ref/chosenbox) (EE version, for comparison) |

Two names can mislead:

- iDempiere `Searchbox` is not the ZK `Searchbox` component (`org.zkoss.zkmax.zul.Searchbox`, EE). It is iDempiere's own text box with a button, used by search editors.
- The chosen multiple selection editors (`WChosenboxListEditor`, `WChosenboxSearchEditor`, `ChosenSearchBox`) use `org.zkoss.addon.chosenbox.Chosenbox`. This class is a copy of the ZK Chosenbox add-on kept in `org.adempiere.ui.zk/WEB-INF/src`. Its header says "Copyright (C) 2011 Potix Corporation" and "LGPL Version 3.0". It is registered as component `chosenbox` in `org.adempiere.ui.zk/WEB-INF/src/metainfo/zk/lang-addon.xml`. The current ZK Chosenbox is `org.zkoss.zkmax.zul.Chosenbox` and needs EE.

## ZK editions

ZK comes in three editions: Community Edition (CE), Professional Edition (PE) and Enterprise Edition (EE). All three share the same core architecture and programming model ([ZK feature comparison](https://docs.zkoss.org/zk_dev_ref/upgrade_tips/edition_upgrade)). PE adds `zkex.jar`. EE adds `zkmax.jar` and further jars such as `za11y.jar` (accessibility) and `client-bind.jar` (client MVVM). These jars come on top of the CE jars (`zk.jar`, `zul.jar` and others), which every edition ships ([ZK binary distribution](https://docs.zkoss.org/zk_installation_guide/the_content_of_zk_binary_distribution)). ZK Charts, ZK Pivottable and Keikai Spreadsheet are separate add-ons with their own licenses, usable with any edition.

The following features matter to an ERP client and are not available in CE 10.3. The last column is what the feature could change in iDempiere. None of it exists in core today.

| Feature | Edition | What it could change in iDempiere |
| --- | --- | --- |
| [Accessibility module `za11y`](https://docs.zkoss.org/zk_dev_ref/accessibility/accessibility) | EE (since ZK 9.5.0, WCAG 2.0 AA; WCAG 2.2 AA since ZK 11) | ZK widgets render WAI-ARIA attributes and get the keyboard support listed in the "Accessibility" section of each component page, for example [Listbox](https://docs.zkoss.org/zk_component_ref/listbox) and [Tabbox](https://docs.zkoss.org/zk_component_ref/tabbox). <!-- TODO: verify: does za11y also cover iDempiere composites (EditorBox, NumberBox, the copied Chosenbox), or only standard ZK widgets? --> |
| [Frozen smooth scrolling and right-side freeze](https://docs.zkoss.org/zk_component_ref/frozen) | EE in ZK 8.5 to 10.x, all editions from ZK 11 | Frozen columns in grid view could work on tablets, where `GridView` turns them off today. |
| [Tabbox model and renderer](https://docs.zkoss.org/zk_component_ref/tabbox) | EE | Tabs built from a `ListModel` through a `TabboxEngine`. iDempiere builds window tabs in Java code today, so the benefit is unclear. |
| [Biglistbox](https://docs.zkoss.org/zk_component_ref/biglistbox) | EE | A grid for very large two-dimensional data, as an option for wide reports or info windows. |
| [Searchbox](https://docs.zkoss.org/zk_component_ref/searchbox) | EE | A dropdown list with search, an alternative to the iDempiere search and list editors. |
| [Chosenbox](https://docs.zkoss.org/zk_component_ref/chosenbox) | EE | The maintained ZK version of the component that core keeps as an older copy. |
| [Cascader](https://docs.zkoss.org/zk_component_ref/cascader) | EE | Selection from a hierarchy, for example tree-based references. |
| [Coachmark](https://docs.zkoss.org/zk_component_ref/coachmark) | EE | Guided tours that point at fields, for onboarding new users. |
| [Stepbar](https://docs.zkoss.org/zk_component_ref/stepbar) | EE | A step indicator for wizards and multi-step processes. |
| [Client MVVM](https://docs.zkoss.org/zk_mvvm_ref/client_mvvm/) | EE (`client-bind.jar`) | Lower server memory for MVVM pages. The iDempiere client is mostly built in Java, not MVVM, so the effect would be small. |

:::note

Render on demand (ROD) needs a closer look. The ZK feature comparison lists ROD for large grids, trees and lists as an EE capability, and the [ROD page](https://docs.zkoss.org/zk_dev_ref/performance_tips/turn_on_render_on_demand) calls it an EE technique. Yet `zk.xml` in core sets `org.zkoss.zul.grid.rod` to `true`, and `org.idempiere.zk.extra` ships `org.zkoss.zul.impl.CustomGridDataLoader`. <!-- TODO: verify: does org.zkoss.zul.grid.rod have any effect with ZK CE 10.3.0.1? -->

:::

Spreadsheet and pivot views do not need EE in core. iDempiere bundles Keikai open source (`keikai-oss` and `keikai-model-oss` 5.0.0.1.zk10) in the fragment `org.idempiere.keikai`, used by the spreadsheet viewer (see [Configurable Keikai editable](../new-features/v13/configurable-keikai-editable)). The fragment `org.idempiere.zk.pivot` provides its own pivot renderer for the report viewer. <!-- TODO: verify: which JavaScript library backs org.idempiere.zk.pivot (lang-addon.xml declares module "pivot" 2.23.0); it is not ZK Pivottable -->

## Using commercial ZK components from a plugin

ZK publishes a guide for this case: [iDempiere ZK EE Plugin](https://docs.zkoss.org/zk_dev_ref/integration/idempiere_zk_enterprise_plugin), with the example repository `zkoss-demo/zkoss-idempiere-ee-plugin`. Similar guides exist for ZK Charts and Keikai EE.

### How ZK reaches the OSGi runtime

- The CE bundles (`zk`, `zul` and the others) come from the p2 repository `https://idempiere.github.io/binary.file/p2.zk/10.3.0.1`, listed in `base.target`.
- Other ZK jars are embedded in iDempiere bundles: theme jars and ZK Forge add-ons in `org.idempiere.zk.extra`, Keikai in `org.idempiere.keikai`.
- ZK finds components through `metainfo/zk/lang-addon.xml` on the classloader of the web application bundle `org.adempiere.ui.zk`. Core makes add-on bundles visible in two ways:
  - As a fragment with `Fragment-Host: org.adempiere.ui.zk`: `org.idempiere.keikai`, `org.idempiere.zk.pivot`, `org.idempiere.zk.datatable`, `org.idempiere.zk.breeze.theme` and `org.idempiere.zk.iceblue_c.theme`.
  - Through `Require-Bundle` of `org.adempiere.ui.zk`, with the bundle exporting `metainfo.zk`: `org.idempiere.zk.billboard` and `org.idempiere.zk.extra`.

A plugin cannot add itself to the `Require-Bundle` list of `org.adempiere.ui.zk` without changing core. That leaves the fragment route, which is what the ZK guide uses.

### Likely steps

Based on the ZK guide:

1. Build a fragment bundle with `Fragment-Host: org.adempiere.ui.zk` and `Bundle-ClassPath: ., lib/zkex.jar, lib/zkmax.jar, lib/gson.jar`. The EE jars are added next to the CE bundles. They do not replace them.
2. Get the jars from the ZK PE/EE Maven repository (login required) or the evaluation repository ([Maven setup](https://docs.zkoss.org/zk_installation_guide/maven_setup)).
3. Install the fragment and restart the server, so that `org.adempiere.ui.zk` resolves with the fragment attached.
4. Put forms and ZUL files that use EE components in a normal plugin. The guide loads ZUL from the plugin with a `~./` path and switches the thread context classloader to the plugin classloader around `Executions.createComponents`.
5. Make Tycho resolve the EE classes at build time, for example with a dependency-copy step or by adding the EE bundles to your own target platform. The iDempiere target platform does not contain them.

### Risks

- Version lock. Core pins ZK 10.3.0.1, and the EE jars must match it. Each ZK upgrade in core means new EE jars and a rebuilt fragment. <!-- TODO: verify: is 10.3.0.1 an official ZK release with matching zkex/zkmax builds, or an iDempiere build hosted at binary.file/maven.zk? -->
- Build and target platform. A second, licensed repository enters the build. CI needs credentials for it.
- Evaluation copies. The evaluation build logs a warning and stops working sixty days after installation ([feature comparison](https://docs.zkoss.org/zk_dev_ref/upgrade_tips/edition_upgrade)).
- Name clash. Core registers its own component `chosenbox`, and `zkmax.jar` defines a `chosenbox` component too. <!-- TODO: verify: which definition wins when both lang-addon files load? -->
- Themes. The embedded `breeze.jar` already exports style packages for `zkex` and `zkmax` widgets (`org.idempiere.zk.extra/META-INF/MANIFEST.MF`). iDempiere's own theme CSS was not written for EE widgets. <!-- TODO: verify: do EE components look right with the iDempiere default theme? -->
- Upgrades. Core changes that rely on CE behaviour, such as the frozen column workaround in `GridView`, can behave differently once EE classes are present.

:::note

Open questions for anyone who tries this route: does the ZK guide (written against `release-12` and `release-13`) still work on iDempiere 14, and does anything in core break when `zkex` and `zkmax` are on the classpath? The ZK guide also sets `org.zkoss.zkmax.au.IWBS.disable=true` in the fragment, without explaining why.

:::

### Licensing

- iDempiere is licensed under the GNU General Public License version 2 (`LICENSE.md` and `license.html` in the core repository).
- ZK CE is available under the LGPL ([Maven setup](https://docs.zkoss.org/zk_installation_guide/maven_setup)). The copied Chosenbox source in core says "LGPL Version 3.0".
- `zkex.jar`, `zkmax.jar`, `za11y.jar` and `client-bind.jar` are marked "Commercial" in the [ZK binary distribution](https://docs.zkoss.org/zk_installation_guide/the_content_of_zk_binary_distribution). ZK lists its license terms at [zkoss.org/license](https://www.zkoss.org/license). <!-- TODO: verify: the license page could not be fetched (HTTP 403); confirm current wording, including any open source license option for PE/EE -->

:::warning

This page does not give a legal opinion. Combining a commercially licensed ZK edition with a GPLv2 application can raise license compatibility questions. Get legal review before anyone distributes such a combination.

:::

## Related pages

- [How fields work](./design-system-draft/principles#how-fields-work)
- [Floorplans: object page](./design-system-draft/floorplans#object-page)
- [Web UI themes](../basic-development/plugin-development/plugin-webui-themes)
- [ZK documentation](https://docs.zkoss.org/)
