---
name: inkscape-align-distribute
title: "Alignment anchors and equal gaps"
description: "Anchor a layout, distribute unequal widths and enforce minimum gaps."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Align and Distribute", "Relative to", "Equal gaps", "Remove overlaps"]
sources:
  - title: "Inkscape · Guide · Align and Distribute"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/align-and-distribute.html"
  - title: "Inkscape · 1.4.2 source · align-and-distribute.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/align-and-distribute.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Alignment anchors and equal gaps

Anchor a layout, distribute unequal widths and enforce minimum gaps.

1. Open **Object → Align and Distribute** with **⇧⌘A** (**Ctrl+Shift+A**). Set **Relative to** to the page, selection area or first or last selected object.

2. Choose an edge or center axis. Enable group treatment to keep internal offsets when aligning the entire selection to a page.

![Alignment anchors and equal gaps · Shared edge · Equal gaps · Remove overlaps](./assets/controls.svg)

3. For three or more objects, distribute centers for equal pitch or gaps for equal whitespace. With fixed outer edges the gap is **(span − total widths) / (count − 1)**.

4. In **Remove overlaps**, set horizontal and vertical minimum gaps in pixels and apply. The calculation uses bounding boxes, including empty space around irregular outlines.
