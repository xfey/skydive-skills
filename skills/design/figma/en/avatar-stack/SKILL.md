---
name: figma-avatar-stack
title: "Negative gaps and Canvas stacking order"
description: "Set an explicit overlap and choose which end of an Auto Layout stack draws on top."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [negative gap, canvas stacking, overlap, Auto Layout]
sources:
  - title: "Use the horizontal and vertical flows in auto layout"
    url: "https://help.figma.com/hc/en-us/articles/31289464393751-Use-the-horizontal-and-vertical-flows-in-auto-layout"
  - title: "Use auto layout with CSS Flexbox in mind"
    url: "https://help.figma.com/hc/en-us/articles/42031586813719-Use-auto-layout-with-CSS-Flexbox-in-mind"
  - title: "Figma高阶技能卡②丨掌握自动布局，你的设计生产效率才能指数级提升！ | 人人都是产品经理"
    url: "https://www.woshipm.com/share/6160518.html"
---

# Negative gaps and Canvas stacking order

Canvas stacking changes the drawing order of overlapping siblings while keeping their order in **Layers**.

- Apply **Shift+A** or use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Add auto layout**. Choose **Horizontal** for overlap along X or **Vertical** for overlap along Y.

- **Gap** accepts negative numbers. A gap of **−12** overlaps adjacent bounds by 12 px. Enter a number because **Auto** spacing can bottom out at zero.

- With **Hug contents**, the unwrapped span equals the sum of item sizes plus (count − 1) × gap and both padding edges. Four 40 px items with a −12 px gap occupy 124 px before padding.

![The same layer order produces two different visible overlaps](./assets/avatar-stack.svg)

- Open **Auto layout settings → Canvas stacking**. **First on top** places the first child above later siblings.

- **Last on top** gives the final child priority. Use an **Inside** stroke to separate adjacent edges within each item’s bounds.
