---
name: gimp-selection-path-conversion
title: "Selection tracing and conversion back to a mask"
description: "Trace a pixel boundary, simplify its nodes and return it to selection coverage."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["To Path", "Selection from Paths", "Tracing", "Nodes", "Selections"]
sources:
  - title: "GIMP 3.0 — To Path"
    url: "https://docs.gimp.org/3.0/en/gimp-selection-to-path.html"
  - title: "GIMP 3.0 — Paths Dialog"
    url: "https://docs.gimp.org/3.0/en/gimp-path-dialog.html"
  - title: "GIMP 3.0 — Selection From Paths"
    url: "https://docs.gimp.org/3.0/en/gimp-path-selection-replace.html"
---

# Selection tracing and conversion back to a mask

A path represents contours. A graded selection also stores partial pixel coverage that tracing cannot preserve exactly.

`Select > To Path`

1. Save a feathered original with `Select > Save to Channel` first. Trace the active selection and open `Windows > Dockable Dialogs > Paths`.
2. For tighter control **Shift**-click the selection-to-path button in Paths to expose advanced fitting settings. Compare node density along smooth sections.
3. Use **B** on the visible path to move nodes and refine tangents. Check interior contours that should remain open holes.

![Pixel outline · Fitted nodes · Edited curve](./assets/diagram.svg)

4. Choose `Select > Selection from Paths` (**Shift+V**) for a fresh selection. The path remains available after conversion.
5. To merge with a selection, use the path-to-selection button with **Shift** to add or **Cmd** (Windows/Linux **Ctrl**) to subtract. Feather again if needed.
