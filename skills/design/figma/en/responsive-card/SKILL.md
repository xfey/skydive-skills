---
name: figma-responsive-card
title: "Nested Auto Layout sizing and Ignore auto layout"
description: "Resolve width and height across nested frames and position independent layers with constraints."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Auto Layout, Fill container, Hug contents, Ignore auto layout, Fixed, absolute position]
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

# Nested Auto Layout sizing and Ignore auto layout

Each axis resolves independently. A parent can supply a definite width while its height follows the content.

- **Auto layout** — Select sibling layers and press **Shift+A** or find **Add auto layout** in Quick Actions **Cmd+K** (Windows **Ctrl+K**). Set **Horizontal** or **Vertical** at each nesting level.

- **Fixed** keeps a dimension constant. **Hug contents** fits in-flow children, gaps and padding. A child set to **Fill container** needs available space on that axis, so its parent cannot keep hugging that axis.

- **Fill container** shares remaining space among flexible siblings. For nested text, propagate Fill width down through each wrapper and use **Hug contents** height with **Auto height** text.

![Width and height rules for the parent, row and text column](./assets/nesting.svg)

- **Ignore auto layout** removes a child from spacing and parent sizing. Set **Position → Constraints**, then adjust **X/Y**. Use **Layers** to control overlap.

- **Width check** — With one flexible column, subtract horizontal padding, fixed widths and gaps. If that column stops shrinking, check intermediate widths and minimums.

![A narrower parent reduces the Fill width while the ignored layer keeps its offset](./assets/reflow.svg)
