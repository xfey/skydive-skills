---
name: tableau-floating-layout
title: "Floating placement, object order and pixel nudges"
description: "Position overlays precisely and control the relationship between dashboard size and object bounds."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Floating", "Tiled", "Layout", "Grid"]
sources:
  - title: "Tableau · Size and Lay Out Your Dashboard"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dashboards_organize_floatingandtiled.htm"
  - title: "Tableau · Format Dashboard Objects"
    url: "https://help.tableau.com/current/pro/desktop/en-us/Formatting_Dashboard_Objects.htm"
  - title: "Tableau · Create a Dashboard"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dashboards_create.htm"
---

# Floating placement, object order and pixel nudges

A floating object occupies its own rectangle over the dashboard. Moving it leaves the tiled layout underneath unchanged.

1. Under **Dashboard → Size** choose **Fixed Size** for exact overlays. **Range** constrains resizing between limits, while **Automatic** follows the available window.

2. Choose **Floating** or hold `Shift` while dragging an object onto the dashboard. Select obscured items in **Layout → Item Hierarchy** and adjust their front-to-back order.

![Tiled · Floating · Resize](./assets/controls.svg)

3. In **Layout** edit X and Y from the top-left origin, then width and height. Use **Dashboard → Show Grid** to line up neighboring edges.

4. Arrow keys move a selected floating item by 1 px, `Shift` plus an arrow by 10 px. Add `⌥` (Windows `Alt`) to resize by the same increments.
