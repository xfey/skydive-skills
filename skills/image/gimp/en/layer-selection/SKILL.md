---
name: gimp-layer-selection
title: "Multi-layer selection, movement and locks"
description: "Move scattered layers together and protect position, pixels or transparency independently."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Layers", "Multi-selection", "Layer sets", "Locks", "Move"]
sources:
  - title: "GIMP 3.0 — Image Structure Related Dialogs"
    url: "https://docs.gimp.org/3.0/en/gimp-dialogs-structure.html"
  - title: "GIMP 3.0 — Move"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-move.html"
  - title: "GIMP - GIMP 3.0 Release Notes"
    url: "https://www.gimp.org/release-notes/gimp-3.0.html"
---

# Multi-layer selection, movement and locks

GIMP 3.0 uses row selection for joint operations. In 2.10 chain icons linked layers for transforms.

`Windows > Dockable Dialogs > Layers` · **Cmd+L** (Windows/Linux **Ctrl+L**)

1. Click a row, then **Shift**-click another to extend a range. **Cmd**-click (Windows/Linux **Ctrl**-click) toggles individual rows.
2. Check the selection count above the stack. Click the search icon and type a name fragment to select matching layers.
3. Use the plus button below the search to save a named set. Recall it from the same popover.

![Layer list · Selected rows · Shared offset](./assets/diagram.svg)

4. Press **M**, choose the layer target and **Move the selected layers**. Picking under the pointer can change the target.
5. Click the lock column to protect position and size, pixel edits or alpha separately. Return to one layer for single-target filters.
