---
name: rhino-trimmed-surfaces
title: "Trim boundaries, underlying surfaces and merging"
description: "Distinguish removing visible regions from reducing or merging the underlying surface."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Trim", "Split", "Untrim", "ShrinkTrimmedSrf", "MergeSrf"]
sources:
  - title: "McNeel · Rhino 8 · Trim"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/trim.htm"
  - title: "McNeel · Rhino 8 · Split"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/split.htm"
  - title: "McNeel · Rhino 8 · ShrinkTrimmedSrf"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/shrinktrimmedsrf.htm"
  - title: "McNeel · Rhino 8 · MergeSrf"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/mergesrf.htm"
---

# Trim boundaries, underlying surfaces and merging

A trimmed face retains an underlying rectangular parameter domain. The trim loops decide which portion appears.

- For **Trim** (`_Trim`, ⌘+T, Windows Ctrl+T), select cutters first and click portions to discard. For **Split** (`_Split`), select objects to divide first, then cutters. All pieces remain.

- **Surface → Surface Edit Tools → Untrim** (`_Untrim`) removes a selected trim boundary. Keep the trim curve to reuse its outline.

![Trim boundaries, underlying surfaces and merging · Trim / Untrim / ShrinkTrimmedSrf](./assets/controls.svg)

- **Shrink Trimmed Surface** (`_ShrinkTrimmedSrf`) reduces the underlying domain around the remaining trims. Subsequent untrimming only recovers the smaller surface.

- **Merge** (`_MergeSrf`) needs shared full-length untrimmed edges. **Smooth** and **Roundness** control rounding across the former seam. Keep separate joined faces when the edge must remain editable.
