---
name: inkscape-boolean-areas
title: "Union, Difference, Intersection and Exclusion"
description: "Resolve overlapping filled areas with control over operand order."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Union", "Difference", "Intersection", "Exclusion"]
sources:
  - title: "Inkscape · Guide · Boolean Operations"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/boolean-operations.html"
  - title: "Inkscape · 1.4.2 source · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Union, Difference, Intersection and Exclusion

Resolve overlapping filled areas with control over operand order.

1. Select overlapping paths. **Path → Union** (`⌘+`, `Ctrl++`) keeps all covered area and removes internal boundaries. Convert thick strokes first if their width must count.

2. **Difference** (**⌘−**, **Ctrl+−**) subtracts the upper path from the lower. Change stacking order with **Page Up/Down** to reverse the operands.

![Union, Difference, Intersection and Exclusion · Union · Difference · Exclusion](./assets/controls.svg)

3. **Intersection** (`⌘*`, `Ctrl+*`) retains only common area. Disjoint operands can leave no visible result.

4. For two paths **Exclusion** (**⌘^**, **Ctrl+^**) keeps both non-overlapping regions and removes their shared center. The originals are consumed by these commands.
