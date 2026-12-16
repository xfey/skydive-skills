---
name: unity-prefab-unpack
title: "Unpack depth for nested Prefabs and Variants"
description: "Detach an outer instance, expose a variant's base link or remove every nested Prefab connection."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Prefab", "Unpack", "Unpack Completely", "Variant"]
sources:
  - title: "Unity 6 · Revert a prefab instance to a GameObject"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/UnpackingPrefabInstances.html"
  - title: "Unity 6 · Nest prefab instances in other prefabs"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/NestedPrefabs.html"
---

# Unpack depth for nested Prefabs and Variants

**Hierarchy → right-click instance root → Prefab → Unpack**

Detach an outer instance, expose a variant's base link or remove every nested Prefab connection.

- Select the outer scene instance. If a nested object is selected, locate the root whose connection you intend to remove.

- For a regular Prefab, **Unpack** converts the root into an ordinary GameObject. Its effective component values and added children remain in place.

- The source asset stays in Project. Further edits to it no longer propagate through the removed connection. Other linked scene instances still receive updates.

![Nested Both connected · Unpack Child linked · Completely No Prefab links](./assets/controls.svg)

- Nested Prefabs retain their own links after a single unpack. Select a blue child root to inspect its **Open**, **Select** and **Overrides** controls.

- For a **Prefab Variant**, one Unpack leaves an instance of the base Prefab. Values that differed in the variant become instance overrides on that base.

- Choose **Prefab → Unpack Completely** to remove all nested and base connections at once. Material and mesh asset references remain shared.
