---
name: power-bi-small-multiples
title: "Small multiples and synchronized axes"
description: "Partition one chart into comparable panels and control grid density."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Small multiples", "Grid", "Axes"]
sources:
  - title: "Create small multiples in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-small-multiples"
  - title: "Line charts in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-line-chart"
---

# Small multiples and synchronized axes

Small multiples repeat one visual definition for each category of a partitioning field.

1. Create a bar, column, line or area chart. Bind the common axis and measure first.

2. Drag the grouping column to **Visualizations → Small multiples**. A legend would split series inside each panel instead.

![One measure · four partitions](./assets/controls.svg)

3. The grid starts at 2 × 2. In **Format** adjust rows and columns up to 6 × 6. Additional panels load as you scroll.

4. Sort the categories to control panel order from left to right, then top to bottom. Use panel titles to identify the partition.

5. With synchronized axes, read the Y scale at each row's left and the X scale below each column. Keep common limits for comparing magnitudes.
