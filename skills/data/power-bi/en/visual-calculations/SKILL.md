---
name: power-bi-visual-calculations
title: "Visual calculations over the displayed matrix"
description: "Compute running totals, moving averages and parent shares along a visual axis."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Visual calculations", "RUNNINGSUM", "MOVINGAVERAGE", "PREVIOUS", "COLLAPSE"]
sources:
  - title: "Create visual calculations | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-visual-calculations-create"
  - title: "Visual calculations | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-visual-calculations-overview"
  - title: "PREVIOUS | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/dax/previous-function-dax"
  - title: "MOVINGAVERAGE | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/dax/movingaverage-function-dax"
  - title: "RUNNINGSUM | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/dax/runningsum-function-dax"
---

# Visual calculations over the displayed matrix

A visual calculation reads aggregated cells of one visual. Model measures remain reusable across visuals.

1. Select a matrix with ordered rows and a value named `Total` → **Home → New visual calculation**. The editor shows a preview, formula bar and visual matrix.

2. Use `Running = RUNNINGSUM([Total], ROWS)` to accumulate down the rows. Use `COLUMNS` for a horizontal sequence.

![Visual matrix · ROWS ↓](./assets/controls.svg)

3. `MOVINGAVERAGE([Total], 3, TRUE(), ROWS)` includes the current cell and up to two preceding cells. `[Total] - PREVIOUS([Total], 1, ROWS)` compares neighbors.

4. In a row hierarchy, `DIVIDE([Total], COLLAPSE([Total], ROWS))` divides by the parent value. For a running sum, set the reset argument to `LOWESTPARENT` to restart at each immediate parent.

5. Choose **Back to report**. Changing sort order changes the preceding cells, so a running total by value differs from one by date.
