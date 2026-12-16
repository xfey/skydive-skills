---
name: figma-arc-donut
title: "Ellipse Arc controls and segment geometry"
description: "Use Start, Sweep and Ratio to calculate arc coverage, ring thickness and adjacent segment offsets."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Arc, ellipse, sweep, ratio]
sources:
  - title: "Arc tool: create arcs, semi-circles, and rings"
    url: "https://help.figma.com/hc/en-us/articles/360040450173-Arc-tool-create-arcs-semi-circles-and-rings"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Ellipse Arc controls and segment geometry

An ellipse retains its Arc controls while its angles and inner radius change.

- Press **O** to create an ellipse. Hover on the right edge and drag the **Arc** handle up or down to expose three handles.

- **Start** measures degrees from the rightmost point. **Sweep** sets the fraction of a turn. A 30% sweep spans **108°**, and changing the sign reverses its direction.

- **Ratio** sets the inner radius relative to the outer radius. For a circle, band thickness is **radius × (1 − ratio)**. A 70% ratio leaves 30% of the radius.

![Three arcs start at 0, 180 and 288 degrees](./assets/arc-donut.svg)

- For contiguous segments duplicate with **Cmd+D** (Windows **Ctrl+D**), preserve the center and add each signed sweep in degrees to the previous start. Normalize angles by a full turn when needed. If the centers drift, select the arcs and search Quick Actions **Cmd+K** (Windows **Ctrl+K**) for **Align horizontal centers** and **Align vertical centers**.

- To close a ring, drag **Sweep** back to the start after setting **Ratio**. Group segments with **Cmd+G** (Windows **Ctrl+G**) to rotate their common origin.
