---
name: figma-library-handoff
title: "Library publishing and selective asset updates"
description: "Publish style changes, enable a library in another file and inspect the values accepted by that file."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [library, text styles, publish, Dev Mode, Ready for dev, handoff]
sources:
  - title: "Create and apply text styles"
    url: "https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles"
  - title: "Publish a library"
    url: "https://help.figma.com/hc/en-us/articles/360025508373-Publish-a-library"
  - title: "Add or remove a library from a design file"
    url: "https://help.figma.com/hc/en-us/articles/1500008731201-Add-or-remove-a-library-from-a-design-file"
  - title: "Review and accept library updates"
    url: "https://help.figma.com/hc/en-us/articles/360039234193-Review-and-accept-library-updates"
  - title: "Dev Mode statuses and notifications"
    url: "https://help.figma.com/hc/en-us/articles/26781702258583-Dev-Mode-statuses-and-notifications"
  - title: "Guide to Dev Mode in Figma"
    url: "https://help.figma.com/hc/en-us/articles/15023124644247-Guide-to-Dev-Mode-in-Figma"
  - title: "产品设计提效，10 分钟学会 Figma 组件库的搭建和使用 | 人人都是产品经理"
    url: "https://www.woshipm.com/ucd/5564773.html"
---

# Library publishing and selective asset updates

Publishing makes a revision available to subscribed files. Each file chooses which updates to accept. Library publishing requires a supported plan.

- **Create style** — Open the style picker beside **Typography**, click **+**, name the style and select **Create style**. Use the edit icon to revise an existing definition.

- **Assets → Libraries → This file → Publish** lists pending changes. Select assets, add release notes and click **Publish**. Repeat after changing a source definition.

- In the consuming file, open **Assets → Libraries** and click **Add to file** beside the library. Apply a published style from the matching property picker.

![Publication and acceptance occur in separate files](./assets/release.svg)

- **Review library updates → Updates** shows pending assets. Turn on **Show updates for all pages** to widen the list. **Update** accepts one asset across the file, **Update all** accepts all listed assets.

- With a Full or Dev seat, press **Shift+D**. Select a linked layer and switch **Inspect** to **List** to read resolved properties such as line height. Editors can mark the updated frame in Design with Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Mark as ready for dev**.

![An updated line height changes the total height of auto-height text](./assets/inspect.svg)
