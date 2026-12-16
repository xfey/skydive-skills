---
name: kicad-board-statistics
title: "Board dimensions, component counts and drill statistics"
description: "Reconcile footprint totals, usable area and drill groups before export."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Board Statistics", "Drill Holes", "Board Area", "Footprint Count"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Board Statistics"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#board-statistics"
  - title: "KiCad 9.0 · PCB Editor · Drill files"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#drill-files"
---

# Board dimensions, component counts and drill statistics

In the PCB Editor choose **Inspect → Show Board Statistics**. The general tab lists board width, height and area alongside object counts.

- **Area** follows the board contour. Toggle hole subtraction to compare gross area with the figure excluding through holes.

- **Footprints** are grouped by side and mounting type. Excluding padless footprints changes the count. A BOM may also omit DNP or excluded symbols.

![Board extent · Footprint count · Hole groups](./assets/controls.svg)

- **Drill Holes** groups by shape, X/Y size, plating, pad or via type and layer span. Equal diameters can appear on different rows.

- **Generate Report File** records the summary. Compare plated, unplated and slotted groups with the drill map using the same board revision.
