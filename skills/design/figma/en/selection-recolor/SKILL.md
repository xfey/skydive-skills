---
name: figma-selection-recolor
title: "Selection colors and bulk variable binding"
description: "Isolate layers by paint, replace raw fills and strokes and distinguish style and variable references."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Selection colors, color variables, migration, styles]
sources:
  - title: "View and adjust colors in a mixed selection"
    url: "https://help.figma.com/hc/en-us/articles/360042553434-View-and-adjust-colors-in-a-mixed-selection"
  - title: "Apply variables to designs"
    url: "https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs"
  - title: "详解｜为做组件，Figma 更新了哪些功能？ | 人人都是产品经理"
    url: "https://www.woshipm.com/pd/5868812.html"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Selection colors and bulk variable binding

**Selection colors** appears for a mixed selection and groups paints by raw values, styles and variables.

- Select the containing frame or multiple layers. Expand **Selection colors**. Each distinct solid or gradient paint appears once.

- Click a row’s target icon to select matching layers. **Shift**-click in **Layers** to remove layers that should keep the original value. To search beyond the selection, run Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Select all with same fill** on a single layer.

- For raw colors, click the swatch to edit the paint or the **Style** icon to open **Libraries**. Select a square variable swatch or a circular style swatch.

![Selected layers receive a semantic reference while excluded layers retain the raw value](./assets/selection-recolor.svg)

- For linked colors, click the style or variable to replace the reference. **Detach** returns the selected application to a local value.

- If only one color remains, use the **Fill** or **Stroke** picker directly. Hidden paints, masks and image fills are omitted from the summary.
