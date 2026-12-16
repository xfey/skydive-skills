---
name: inkscape-fill-rule
title: "Even-odd and nonzero fill rules"
description: "Control holes in nested or self-intersecting subpaths without cutting them."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Fill rule", "Even-odd", "Nonzero", "Reverse"]
sources:
  - title: "Inkscape · Guide · The Fill and Stroke Dialog"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/fill-and-stroke-dialog.html"
  - title: "Inkscape · 1.4.2 source · fill-style.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/widget/fill-style.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Even-odd and nonzero fill rules

Control holes in nested or self-intersecting subpaths without cutting them.

1. Use **Path → Combine** (**⌘K**, **Ctrl+K**) for separate closed contours that must share one fill. Independent objects evaluate their own interiors.

2. Open **Object → Fill and Stroke → Fill**. The even-odd rule fills points crossed an odd number of times by a ray from outside.

![Even-odd and nonzero fill rules · Nested contours · Even-odd · Nonzero, same way](./assets/controls.svg)

3. Nonzero counts crossings with direction. Two nested loops in the same direction remain solid. Opposite directions cancel and reveal a hole.

4. With **N**, select nodes only on the inner loop and press **Shift+R** to reverse that subpath. Reversing both loops preserves their relative direction.
