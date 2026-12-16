---
name: pages-boolean-shapes
title: "Unite, Intersect, Subtract and Exclude"
description: "Predict the surviving areas of overlapping shapes and split compound outlines."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Unite", "Intersect", "Subtract", "Exclude"]
sources:
  - title: "Combine or break apart shapes in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/combine-or-break-apart-shapes-tan719325126/16.0/mac/1.0"
  - title: "Keyboard shortcuts for Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/keyboard-shortcuts-tanc0ffef022/16.0/mac/1.0"
---

# Unite, Intersect, Subtract and Exclude

Predict the surviving areas of overlapping shapes and split compound outlines.

1. ⇧-click touching or overlapping shapes on one page. Open `Format > Arrange` and use the bottom buttons. Duplicate with ⌘D first if you need to retain the separate paths.

2. **Unite** merges filled areas into a single shape. **Intersect** retains only their shared region, so two merely touching boundaries give no filled overlap.

3. **Subtract** cuts the front shape out of the back one. Bring the cutter forward with ⇧⌘F before selecting both. Swapping the selection order leaves layer order intact.

![Unite — Both shapes · Intersect — Overlap only · Subtract — Back minus front · Exclude — Outer regions](./assets/diagram.svg)

4. **Exclude** removes the overlap while preserving both outer regions. A shape fully enclosed by the other makes a hole.

5. Use `Format > Shapes and Lines > Break Apart` for compound artwork or a supported SVG. Ungroup if the parts still select together. A single merged contour may have no separate parts to recover.
