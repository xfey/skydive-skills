---
name: kicad-align-lock-group
title: "Placement alignment, grouping and locks"
description: "Space objects relative to a fixed reference and preserve their arrangement."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Align", "Distribute", "Grouping", "Lock"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Locking"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#locking"
  - title: "KiCad 9.0 · PCB Editor · Groups"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#groups"
  - title: "KiCad 9.0 · PCB Editor · Aligning objects"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#aligning_objects"
  - title: "KiCad 9.0 · PCB Editor · Distributing objects"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#distributing_objects"
---

# Placement alignment, grouping and locks

Select board items and right-click **Align/Distribute**. Keep the pointer over the selected object that should serve as the alignment reference.

- **Align** moves items on one axis. With the pointer outside the selection, an extreme item supplies the reference, such as the leftmost for left alignment.

- **Distribute** keeps the two outermost objects fixed and spaces the others between them in their current order.

![Initial positions · Align edges · Distribute](./assets/controls.svg)

- **Grouping → Group Items** makes a rigid selection for moves and rotations. Right-click **Enter Group** to edit a member. Press **Esc** to leave.

- **L** toggles locking. Disable locked items in the Selection Filter to omit them from box selections. Re-enable selection before unlocking.
