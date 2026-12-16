---
name: unity-prefab-mode
title: "Prefab Mode in isolation and in context"
description: "Compare the asset with its surroundings and preview instance differences while editing the source."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Prefab Mode", "Context", "Auto Save"]
sources:
  - title: "Unity 6 · Edit prefab assets"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/EditingInPrefabMode.html"
  - title: "Unity 6 · Create prefabs"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/CreatingPrefabs.html"
---

# Prefab Mode in isolation and in context

**Project → Prefab → Open**

Compare the asset with its surroundings and preview instance differences while editing the source.

- Double-click the asset to enter isolation. The Hierarchy switches to the Prefab contents.

- From a scene instance click the Hierarchy arrow or **Inspector → Open** to edit in context. **Option** (Alt) + click opens in isolation.

- The surrounding scene is locked. Switch **Context** between **Normal**, **Gray** for dimmed surroundings and **Hidden** to suppress them.

![Isolation Asset only · Gray Locked context · Hidden Hide context](./assets/controls.svg)

- Enable **Show Overrides** to preview instance values. Turn it off to edit the underlying values of those properties.

- With **Auto Save** enabled, edits propagate as you work. Disable it and use **⌘S** (Ctrl+S) to group expensive updates.

- Use the breadcrumb to return from a nested asset or the Hierarchy back arrow to leave. Instances keep their own overrides.
