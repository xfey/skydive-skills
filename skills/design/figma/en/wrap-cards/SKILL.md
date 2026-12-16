---
name: figma-wrap-cards
title: "Auto Layout Wrap and min/max sizing"
description: "Control line breaks with Wrap and bound the width of flexible children with min and max values."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Auto Layout, Wrap, min width, max width, Fill container]
sources:
  - title: "Guide to auto layout in Figma"
    url: "https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma"
  - title: "Use the horizontal and vertical flows in auto layout"
    url: "https://help.figma.com/hc/en-us/articles/31289464393751-Use-the-horizontal-and-vertical-flows-in-auto-layout"
  - title: "Figma高阶技能卡②丨掌握自动布局，你的设计生产效率才能指数级提升！ | 人人都是产品经理"
    url: "https://www.woshipm.com/share/6160518.html"
  - title: "Baseline #25 – Using Auto Layout in Figma"
    url: "https://newsletter.baselinedesign.com/baseline-25-using-auto-layout-in-figma/"
---

# Auto Layout Wrap and min/max sizing

Wrap moves items to the next row in horizontal flow or the next column in vertical flow.

- Press **Shift+A** or find **Add auto layout** in Quick Actions **Cmd+K** (Windows **Ctrl+K**). Choose the flow and turn on **Wrap**. Constrain the parent on the flow axis with **Fixed** or **Fill container**.

- For horizontal flow, let the parent height **Hug contents** to accommodate new rows. Horizontal **Gap** separates items and vertical **Gap** separates rows.

- Set child width to **Fill container**. Open the width menu for **Add min width** and **Add max width**. The minimum limits shrinkage and the maximum caps expansion.

![Three flexible children wrap to two rows and the final item stops at its maximum](./assets/wrap-cards.svg)

- For N equal items, the narrowest unwrapped width is **N × minimum + (N − 1) × gap + horizontal padding**. With a 188 px minimum, 16 px gap and 16 px padding on each side, three items need 628 px.

- Each row distributes available space independently. A lone item grows to the maximum. Remove that limit for a full-width last row.
