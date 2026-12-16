---
name: figma-responsive-columns
title: "Layout guide columns and resize constraints"
description: "Calculate column spans from margins and gutters and anchor child edges to stretch columns."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [layout guide, layout grid, constraints, breakpoints, Stretch]
sources:
  - title: "Create layout guides"
    url: "https://help.figma.com/hc/en-us/articles/360040450513-Create-layout-guides"
  - title: "Apply constraints to define how layers resize"
    url: "https://help.figma.com/hc/en-us/articles/360039957734-Apply-constraints-to-define-how-layers-resize"
  - title: "Combine layout guides and constraints"
    url: "https://help.figma.com/hc/en-us/articles/360039957934-Combine-layout-guides-and-constraints"
  - title: "Grid Systems for Screen Design | Figma Blog"
    url: "https://www.figma.com/blog/grid-systems-for-screen-design/"
---

# Layout guide columns and resize constraints

**Layout guide** (formerly Layout grid) divides a regular frame into alignment references. Child positioning still depends on **Constraints**.

- **Design → Layout guide → +** adds a guide. Open its settings and switch **Grid** to **Columns**. **Stretch** distributes the available width across **Count** columns.

- **Column width** equals (frame width − 2 × Margin − (Count − 1) × Gutter) ÷ Count. A span of N columns includes N − 1 internal gutters.

![A stretch guide with two different column spans](./assets/desktop.svg)

- **Position → Constraints → Left and right** anchors a direct child’s edges to the nearest stretch columns. With fixed guides, constraints reference the frame edges.

- Resize with **V**. For another breakpoint, change **Count**, **Margin** and **Gutter** and realign affected children. Resizing alone keeps the column count.

- Toggle guides with **Shift+G** or search Quick Actions **Cmd+K** (Windows **Ctrl+K**) for **Show or hide layout guide**.

![Changing Count recalculates column widths and may require new spans](./assets/mobile.svg)
