---
name: figma-grid-dashboard
title: "Grid Auto Layout tracks, fractions and spans"
description: "Combine fixed and fractional tracks and span a child across multiple rows or columns."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Auto Layout, Grid, column span, row span, fr]
sources:
  - title: "Use the grid auto layout flow"
    url: "https://help.figma.com/hc/en-us/articles/31289469907863-Use-the-grid-auto-layout-flow"
  - title: "Guide to auto layout in Figma"
    url: "https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma"
---

# Grid Auto Layout tracks, fractions and spans

**Grid** in Auto Layout positions children in cells. **Layout guide** provides alignment references.

- Press **Shift+A** or run **Add auto layout** in Quick Actions **Cmd+K** (Windows **Ctrl+K**). Choose **Flow → Grid**. Set row and column counts and adjust horizontal and vertical gaps separately.

- **Track sizing** — Hover above a column or to the left of a row and click the blue track label. Use a number for a fixed track or **Hug contents** for content-based sizing.

- **Fill container** tracks share remaining space in **fr** units after padding, gaps and fixed tracks. A **2fr** track gets twice the share of a **1fr** track.

![A two-column span and a two-row span in a grid with a fixed final column](./assets/grid-dashboard.svg)

- On the child, set **Fill container** on the spanning axis. Change **Column span** or **Row span** in the sidebar, or drag a span handle across cells.

- Dragging a track boundary changes it to fixed sizing. Reapply **Fill container** to restore fractional resizing.
