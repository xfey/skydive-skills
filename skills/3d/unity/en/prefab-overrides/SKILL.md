---
name: unity-prefab-overrides
title: "Apply and revert Prefab instance overrides"
description: "Trace a changed field to its target asset and choose property, component or whole-instance scope."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Prefab", "Overrides", "Apply All", "Revert"]
sources:
  - title: "Unity 6 · Override prefab instances"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/PrefabInstanceOverrides.html"
  - title: "Unity 6 · Prefab instance Inspector reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/prefab-instance-inspector-reference.html"
---

# Apply and revert Prefab instance overrides

**Hierarchy → Prefab instance → Inspector → Overrides**

Trace a changed field to its target asset and choose property, component or whole-instance scope.

- Select the outer root. Expand a changed component to compare asset and instance values side by side.

- A bold property label and blue margin identify an override. The instance keeps this value through later source edits.

- Right-click the field label and choose **Apply to Prefab** with the named target. Other instances inheriting this field receive its value.

![Override Base 2 · local 5 · Apply Base 5 · local 5 · Revert Base 2 · local 2](./assets/controls.svg)

- **Revert** removes just that difference and resumes inheritance. For several fields on one component use its entry in **Overrides**.

- **Apply All** writes eligible differences to the outer Prefab, including structural changes. **Revert All** discards the instance differences instead.

- Root position and rotation are placement defaults excluded from bulk application. Inspect individual targets before applying a nested override.
