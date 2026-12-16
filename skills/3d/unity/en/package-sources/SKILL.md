---
name: unity-package-sources
title: "Package Manager registries, Git and local sources"
description: "Resolve packages by namespace, pin a Git revision or reference a local package manifest."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Package Manager", "Unity Registry", "Git", "Scoped Registries"]
sources:
  - title: "Unity 6 · Install a UPM package from a registry"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/upm-ui-install.html"
  - title: "Unity 6 · Install a UPM package from a Git URL"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/upm-ui-giturl.html"
  - title: "Unity 6 · Use a scoped registry in your project"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/upm-scoped-use.html"
---

# Package Manager registries, Git and local sources

**Window → Package Manager**

Resolve packages by namespace, pin a Git revision or reference a local package manifest.

- Choose **Unity Registry**, search by package name and select **Install**. Check the resolved version under **In Project**.

- For a known ID use **+ → Install package by name** and supply a version when needed. Inspect dependencies before changing versions.

- Choose **+ → Install package from git URL** with Git available. Append `#tag` or a commit hash after # to pin a revision.

![Registry Scope → ID · Git Path + revision · Disk package.json](./assets/controls.svg)

- For a subfolder place `?path=/Packages/com.team.tool` before the revision. **Install package from disk** takes the local **package.json** file.

- In **Edit → Project Settings → Package Manager → Scoped Registries** add Name, URL and Scopes such as `com.team`, then save.

- The most specific matching scope chooses the registry. Browse **My Registries** for its packages. A local disk reference still needs that folder on each machine.
