---
name: inkscape-layers-stack
title: "Layer hierarchy and stacking order"
description: "Move items between parents while controlling visibility, locking and local stacking."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Layers and Objects", "Stacking order", "Visibility", "Lock"]
sources:
  - title: "Inkscape · Guide · Stacking Order"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/stacking-order.html"
  - title: "Inkscape · 1.4.2 source · objects.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/objects.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Layer hierarchy and stacking order

Move items between parents while controlling visibility, locking and local stacking.

1. Open **Layer → Layers and Objects** with **⇧⌘L** (**Ctrl+Shift+L**). Expand rows to distinguish a child from its enclosing group or layer.

2. Toggle a row’s eye or lock. Hidden or locked parents affect their descendants. Double-click a label to give it a searchable name.

![Layer hierarchy and stacking order · Parent and child · Stacking order · Change layer](./assets/controls.svg)

3. Drag a row between siblings to reorder or into a container to reparent it. **Shift+Page Up/Down** moves selected objects to the adjacent layer.

4. **Page Up/Down** raises or lowers within the parent. **Home/End** goes to the top or bottom of that stack. A child cannot rise above its parent’s siblings this way.
