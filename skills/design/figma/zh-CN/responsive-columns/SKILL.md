---
name: figma-responsive-columns
title: "布局参考线的分栏与缩放约束（Layout guide）"
description: "按边距、栏间距计算跨栏宽度，并将子层边缘约束到拉伸分栏。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [布局网格, 栅格系统, 约束, 响应式断点, Layout guide, Stretch]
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

# 布局参考线的分栏与缩放约束（Layout guide）

**Layout guide**（原 Layout grid）在普通画框中提供对齐参考。子层的缩放行为由 **Constraints** 决定。

- 在 **Design → Layout guide → +** 添加参考线，点设置，将 **Grid** 改为 **Columns**。选 **Stretch**，可用宽度按 **Count** 指定的栏数分配。

- **单栏宽度**等于（画框宽度 − 2 × Margin − (Count − 1) × Gutter）÷ Count。跨 N 栏还需计入 N − 1 个内部栏间距。

![拉伸参考线下的两种跨栏宽度](./assets/desktop.svg)

- 直接子层用 **Position → Constraints → Left and right**，使左右边缘锚定最近的拉伸分栏。固定参考线下则以画框边缘为基准。

- 用 **V** 调整画框宽度。切换断点时修改 **Count**、**Margin**、**Gutter**，重新对齐受影响的子层。单改宽度不会改变栏数。

- 按 **Shift+G** 或在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Show or hide layout guide** 切换显示。

![更改 Count 后重新计算栏宽，子层可能需要重新跨栏](./assets/mobile.svg)
