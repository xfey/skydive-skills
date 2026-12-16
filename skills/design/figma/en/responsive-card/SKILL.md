---
name: figma-responsive-card
title: "Responsive cards with nested Auto Layout"
description: "Keep an avatar fixed, let copy wrap, and pin a status badge outside the Auto Layout flow."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Auto Layout, Fill container, Hug contents, Ignore auto layout, responsive card, absolute position]
sources:
  - title: "Guide to auto layout in Figma"
    url: "https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma"
  - title: "Create a responsive card with auto layout and constraints"
    url: "https://help.figma.com/hc/en-us/articles/18894664907287-Create-a-responsive-card-with-auto-layout-and-constraints"
  - title: "Figma高阶技能卡②丨掌握自动布局，你的设计生产效率才能指数级提升！ | 人人都是产品经理"
    url: "https://www.woshipm.com/share/6160518.html"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Responsive cards with nested Auto Layout

In a 360 px profile card, only the copy column should give up width. Each extra line pushes the footer down.

1. Select the name and bio, press **Shift+A** (Windows **Shift+A**) and set `Auto layout > Vertical`, **Gap 4**. Name this frame **Copy**. Quick Actions **Cmd+K** (Windows **Ctrl+K**) also finds `Add auto layout`.
2. Wrap a **48 × 48** avatar and Copy with **Shift+A** as a **Horizontal** row, gap **12**, aligned top left. Wrap the row and footer again as a **Vertical** card, gap **12**, padding **16** on all sides.
3. Set Card to **Fixed width 360** and **Hug contents** for height. From the width menus set Row and the footer, then Copy, then both text layers to **Fill container**. Keep Row and Copy heights on **Hug contents**, text on **Auto height**.

![Card, row and text column with each width and height rule](./assets/nesting.svg)

4. Put a **10 × 10** status dot directly inside Row. Click `Ignore auto layout` (formerly absolute position). In `Position > Constraints` pick **Left** and **Top**, then set **X 38, Y 38**. Keep the dot above the avatar in Layers.
5. Change Card width to **280**. Copy shrinks from **268** to **188 px** (width − 32 padding − 48 avatar − 12 gap). If the row stays wide, check each parent down to the text for a fixed width.

![At 280 px the bio wraps while the dot stays on the avatar](./assets/reflow.svg)
