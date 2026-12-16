---
name: unity-execution-order
title: "Script Execution Order priorities and event phases"
description: "Order existing component types within each event phase and recognize the limits of tied priorities."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Project Settings", "Script Execution Order", "Default Time"]
sources:
  - title: "Unity 6 · Script execution order"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/script-execution-order.html"
  - title: "Unity 6 · Event function execution order"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/execution-order.html"
---

# Script Execution Order priorities and event phases

**Edit → Project Settings → Script Execution Order**

Order existing component types within each event phase and recognize the limits of tied priorities.

- Click **+** and choose an existing MonoBehaviour class, or drag its script asset from Project onto the list.

- The setting applies to the class across instances. It cannot sequence two GameObjects that use the same class.

- Drag entries around **Default Time** or edit their integers. Negative values run earlier and positive later than default zero.

![−100 Early · 0 Default · +100 Late](./assets/controls.svg)

- Numbers define relative order, with no time delay. Values −100 and −10 leave room to insert another class between them.

- Unity repeats the ordering within each event category. For active objects an earlier Update remains in Update and cannot move ahead of the initialization phase.

- Equal values have no guaranteed relative order. Choose **Apply** to keep edits. Remove an entry to drop the Editor override and return to the class default.
