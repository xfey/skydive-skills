---
name: unreal-engine-redirectors-migrate
title: "Repair redirectors and migrate dependencies"
description: "Resave references after moves and transfer the selected asset tree between projects."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Redirectors", "Fix Up Redirectors", "Migrate"]
sources:
  - title: "Epic Games · Asset Redirectors in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/asset-redirectors-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Migrating Assets in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/migrating-assets-in-unreal-engine?application_version=5.6"
---

# Repair redirectors and migrate dependencies

**Content Browser → Filters → Other Filters → Show Redirectors**

Resave references after moves and transfer the selected asset tree between projects.

- Move or rename inside the Content Browser. A redirector at the old path resolves references from unopened packages and can block reuse of the name.

- Right-click the source folder → **Fix Up Redirectors in Folder** or **Update Redirector References** in newer menus. A single redirector also offers Fix Up.

- Fixup resaves referring packages and removes resolved redirectors. Check out read-only referencers and retry if any remain.

![Old path / Redirect · Fix up / Resave · Migrate / Dependencies](./assets/controls.svg)

- Right-click the assets → **Asset Actions → Migrate**. Review **Asset Report**. Deselecting a required dependency can break material or Blueprint links.

- Select the destination project's **Content** directory. Relative paths are preserved. Resolve same-path overwrite prompts individually and enable required plugins in the destination.
