---
name: unity-inspector-selection
title: "Selection recall, Inspector lock and Debug mode"
description: "Retain earlier selections for comparison and inspect serialized fields hidden by the normal Inspector."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Inspector", "Selection History", "Properties", "Debug"]
sources:
  - title: "Unity 6 · Focused Inspectors"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/InspectorFocused.html"
  - title: "Unity 6 · Manage the Inspector window"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/InspectorOptions.html"
---

# Selection recall, Inspector lock and Debug mode

**Window → General → Inspector**

Retain earlier selections for comparison and inspect serialized fields hidden by the normal Inspector.

- The unlocked Inspector follows selection. **⌘** (Ctrl) + click toggles individual objects. Shared properties support multi-edit.

- Click the padlock before moving on. Use **⋮ → Add Tab → Inspector** and dock the second tab beside the first to compare live values.

- Before changing selection use **Assets → Properties** or **Option+Shift+P** (Alt+P). Each selected object gets a dedicated tab.

![Properties Retain tabs · Lock Pin selection · Debug Inspect fields](./assets/controls.svg)

- Revisit a tab and choose **⋮ → Ping** to locate its source. These tabs only retain items you opened. Search field **⌘Z** (Ctrl+Z) recalls earlier queries and leaves object selection unchanged.

- Choose **⋮ → Debug** on the Inspector to examine serialized backing fields and references. Custom controls may disappear and some fields are read-only.

- Return to **⋮ → Normal** for component-specific editors. Unlock to resume following the current selection.
