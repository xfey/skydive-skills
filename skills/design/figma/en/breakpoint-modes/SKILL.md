---
name: figma-breakpoint-modes
title: "Number variables for spacing, radius and responsive typography"
description: "Bind layout and typography fields to number variables and switch their values through a parent frame’s mode."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [variable modes, breakpoints, spacing, radius, typography]
sources:
  - title: "Create and manage variables and collections"
    url: "https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections"
  - title: "Apply variables to designs"
    url: "https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs"
  - title: "Modes for variables"
    url: "https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables"
  - title: "11 uses for variables beyond light and dark mode"
    url: "https://www.alicepackarddesign.com/blog/uses-for-variables-beyond-light-and-dark-mode"
  - title: "详解｜为做组件，Figma 更新了哪些功能？ | 人人都是产品经理"
    url: "https://www.woshipm.com/pd/5868812.html"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Number variables for spacing, radius and responsive typography

Figma Design resolves values by mode. Changing a frame’s width alone does not switch modes. This requires multiple modes per collection.

- Open **Variables → More options → Create collection**. Add a **Number** for each independently controlled property, including padding, gap, radius, font size and line height.

- **New variable mode** copies initial values from the first column. Assign values per breakpoint. Keep the most common mode in the first column as the default.

- Focus any supported number field and press **=** to open the variable picker. Bind **Padding**, **Gap** and **Corner radius** independently. To expose spacing fields on a freeform frame, run Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Add auto layout**.

![Compact and Wide resolve five properties on the same panel](./assets/breakpoint-modes.svg)

- Bind **Font size** and pixel **Line height** separately. On the parent, choose **Appearance → Apply variable mode**. Descendants on **Auto** inherit the selection.

- Dragging on-canvas padding or gap controls can detach number variables. Edit the value in **Variables** to preserve the binding.
