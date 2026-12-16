---
name: figma-responsive-columns
title: "Responsive columns with layout guides and constraints"
description: "Anchor a panel to eight stretch columns, then adapt it to a four-column mobile frame."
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

# Responsive columns with layout guides and constraints

Use a regular frame for the viewport. Figma renamed Layout grid to **Layout guide** in 2025. Its columns guide resizing, while changing the column count for a breakpoint is a manual edit.

1. Select a **1440 px** frame. In `Design > Layout guide` click **+**, open the grid settings icon and change `Grid` to `Columns`. Choose **Stretch**, **Count 12**, **Margin 72**, **Gutter 24**.
2. Snap a direct child panel to columns **1–8**. Each column is **86 px** wide. Set **X 72, W 856** (8 × 86 + 7 × 24). Under `Position > Constraints` choose **Left and right** and **Top**. Give the rail the same constraints across columns **9–12** at **X 952, W 416**.

![Twelve stretch columns with an eight-column panel and four-column rail](./assets/desktop.svg)

3. Resize the parent to **1200 px** with the Move tool (**V**). The panel should become **696 px** wide. Stretch guides anchor edges to the nearest columns. Fixed guides anchor constraints to the frame.
4. Duplicate the frame with **Cmd+D** (Windows **Ctrl+D**). Set width **390**, then edit the guide to **4** columns, **16** margin and **16** gutter. Realign the panel across all four columns at **X 16, W 358**. Move the side rail below it.
5. Toggle guides with **Shift+G** (Windows **Shift+G**) or search `Show or hide layout guide` in Quick Actions **Cmd+K** (Windows **Ctrl+K**).

![At the mobile breakpoint both blocks span four columns with 16 px margins](./assets/mobile.svg)
