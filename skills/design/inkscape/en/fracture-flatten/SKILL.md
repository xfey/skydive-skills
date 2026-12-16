---
name: inkscape-fracture-flatten
title: "Fracture and Flatten visible regions"
description: "Partition every crossing or remove only geometry hidden by objects above."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Fracture", "Flatten", "Visible regions", "Boolean operations"]
sources:
  - title: "Inkscape · Guide · Boolean Operations"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/boolean-operations.html"
  - title: "Inkscape · 1.4.2 source · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Fracture and Flatten visible regions

Partition every crossing or remove only geometry hidden by objects above.

1. Select overlapping filled shapes and inspect their stack in **Layer → Layers and Objects**. Duplicate the set first if the original overlaps must remain editable.

2. **Path → Fracture** (**⇧⌥F**, **Shift+Alt+F**) splits the arrangement into separate regions, including the shared area as its own piece.

![Fracture and Flatten visible regions · Input stack · Fracture · Flatten](./assets/controls.svg)

3. **Path → Flatten** (**Shift+F**) trims obscured lower geometry while leaving the visible top silhouette intact. Raising a different object changes the result.

4. Move a piece to expose its new boundary. These operations partition paths by geometry, so transparency and blend effects can look different once overlaps disappear.
