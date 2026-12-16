---
name: numbers-merge-cells
title: "Merge, unmerge and address cells"
description: "Predict how merging changes typed values, fills and formula ranges."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Merge Cells", "Unmerge Cells", "Cell References"]
sources:
  - title: "Merge or unmerge cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/merge-or-unmerge-cells-tan834b645e7/mac"
  - title: "Add or remove rows and columns in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-or-remove-rows-and-columns-tan504013a74/mac"
  - title: "Keyboard shortcuts for Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/keyboard-shortcuts-tana45192591/mac"
---

# Merge, unmerge and address cells

Predict how merging changes typed values, fills and formula ranges.

1. Select adjacent cells, ⌃-click and choose **Merge Cells** (⌃⌘M). Stay within one region such as the header or body. Selecting whole rows or columns disables the command.

2. A single populated cell contributes its content and formatting. With several populated cells Numbers retains the contents but converts formatted numbers, dates and currency to text.

3. A fill applied to the top-left cell carries across the merge. Use that corner’s address for a direct formula reference.

![Adjacent → B2 · C2 → 12 · 18 · Merge → B2 → Text · Unmerge → B2 · C2 → Text · ∅](./assets/diagram.svg)

4. Include the whole merged area in formula ranges. A merge crossing a range boundary can break a formula or prevent hiding intersecting columns.

5. ⌃-click and choose **Unmerge Cells** (⌃⇧⌘M) to split a prior merge. All content stays at top left and every restored cell inherits the merged formatting.
