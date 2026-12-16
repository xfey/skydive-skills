---
name: unity-addressables-groups
title: "Addressables groups, bundle packing and profiles"
description: "Control which assets travel together and resolve local or remote build and load paths."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Addressables", "Groups", "Profiles", "Bundle Mode"]
sources:
  - title: "Addressables 2.2 · Addressables Groups window reference"
    url: "https://docs.unity3d.com/Packages/com.unity.addressables@2.2/manual/GroupsWindow.html"
  - title: "Addressables 2.2 · Set a build and load path"
    url: "https://docs.unity3d.com/Packages/com.unity.addressables@2.2/manual/profiles-build-load-paths.html"
---

# Addressables groups, bundle packing and profiles

**Window → Asset Management → Addressables → Groups**

Control which assets travel together and resolve local or remote build and load paths.

- With Addressables 2.x installed, create settings on first open. Drag assets into a group and edit their **Address** keys.

- Select the group and expand **Content Packing & Loading**. **Bundle Mode → Pack Together** groups entries, keeping scenes separate from other assets.

- **Pack Separately** splits entries for independent updates. **Pack Together By Label** partitions by each distinct combination of labels.

![Groups Asset addresses · Bundles Packing mode · Profile Build · Load](./assets/controls.svg)

- Open **Window → Asset Management → Addressables → Profiles**. Duplicate values with **Create → Profile** and edit remote path variables.

- Choose **Build & Load Paths** on each group. Build Path writes files to disk. Load Path describes the runtime location, such as a hosted URL.

- In Groups choose the active **Profile** before **Build → New Build → Default Build Script**. Publish remote output at the matching load location.
