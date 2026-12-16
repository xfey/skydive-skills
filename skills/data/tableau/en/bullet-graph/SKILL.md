---
name: tableau-bullet-graph
title: "Bullet bars, target lines and distribution bands"
description: "Assign actual and target measures to separate layers and adjust target-relative bands per cell."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Bullet graph", "Reference line", "Distribution"]
sources:
  - title: "Tableau · Build a Bullet Graph"
    url: "https://help.tableau.com/current/pro/desktop/en-us/qs_bullet_graphs.htm"
  - title: "Tableau · Add Reference Lines, Bands, Distributions, and Boxes"
    url: "https://help.tableau.com/current/pro/desktop/en-us/reference_lines.htm"
---

# Bullet bars, target lines and distribution bands

A bullet graph uses length for the observed value and a perpendicular line for its target.

1. Select two comparable measures and a grouping dimension. Choose **Show Me → Bullet Graph** and place the dimension on **Rows**.

2. If the wrong measure forms the bar, right-click the continuous axis and choose **Swap Reference Line Fields**.

![Measure · Target · Distribution](./assets/controls.svg)

3. Edit the reference line per cell. Match the target aggregation to its grain, for example `MIN` for one target repeated on every underlying row.

4. Edit the distribution to set percentage breakpoints such as 60 and 80 relative to the target. A fixed axis end must accommodate values above the target.
