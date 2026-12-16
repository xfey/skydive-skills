---
name: unity-variants-nesting
title: "Prefab Variants and nested asset ownership"
description: "Distinguish inherited properties from child asset links and route overrides to the correct level."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Prefab Variant", "Nested Prefab", "Base"]
sources:
  - title: "Unity 6 · Create variations of prefabs"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/PrefabVariants.html"
  - title: "Unity 6 · Nest prefab instances in other prefabs"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/NestedPrefabs.html"
---

# Prefab Variants and nested asset ownership

**Project → right-click Prefab → Create → Prefab Variant**

Distinguish inherited properties from child asset links and route overrides to the correct level.

- Open the variant. Its root represents an instance of the base, which can itself be a variant or imported model.

- Edit a component in the variant and save. Unchanged fields follow the base. Reverting the field in the variant restores that link.

- Applying a variant override to its base changes the shared default. Save the variant itself to keep the change specific to that branch.

![Base Inherited fields · Variant Branch override · Nested Linked child](./assets/controls.svg)

- For composition drag another Prefab into the open Prefab hierarchy as a child. Its blue icon indicates an independent asset link.

- Changing the nested instance inside the outer Prefab stores a difference in the outer asset. Opening the child itself edits every use that inherits it.

- In a scene instance right-click an overridden field to inspect named apply targets. Pick the inner asset only for a shared child default.
