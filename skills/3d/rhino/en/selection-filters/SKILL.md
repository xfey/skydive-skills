---
name: rhino-selection-filters
title: "Selection filters, sub-objects and saved sets"
description: "Limit picks to eligible types and recall a set independently of layers."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["SelectionFilter", "SelectionFilterNone", "NamedSelections", "Sub-object selection", "Window", "Crossing"]
sources:
  - title: "McNeel · Rhino 8 · SelectionFilter"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/selectionfilter.htm"
  - title: "McNeel · Rhino 8 · Shortcuts by function"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/user_interface/shortcuts.htm"
  - title: "McNeel · Rhino 8 · NamedSelections"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/namedselections.htm"
---

# Selection filters, sub-objects and saved sets

Open **Filters** on the status bar (`_SelectionFilter`). Eligibility applies to click, window and crossing selection.

- Drag left to right to enclose whole objects or right to left to include crossing objects. Hold Shift to add and ⌘ (Windows Ctrl) to remove.

- Use **⇧⌘+Click** (Windows **Ctrl+Shift+Click**) on a face, edge or vertex inside a parent. Enable **Sub-objects** to filter by those components directly.

![Selection filters, sub-objects and saved sets · Window → / ← Crossing / Sub-object](./assets/controls.svg)

- Hover over the filter bar, hold Shift and check a type for a one-shot filter. Use `_SelectionFilterNone` to reset the filters.

- For repeated access use **Named Selections** (`_NamedSelections`). Save the current set, then recall it or replace its membership from the panel.
