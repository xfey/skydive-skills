---
name: figma-responsive-columns
title: "用布局网格和约束适配桌面与手机断点"
description: "让内容区随十二栏栅格伸缩，再把桌面双栏改排为手机四栏通栏布局。"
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

# 用布局网格和约束适配桌面与手机断点

用普通画框做视口。Figma 在 2025 年把布局网格 Layout grid 改名为 **Layout guide**。拉伸栏会跟着画框缩放，断点处的栏数需要手动改。

1. 选中宽 **1440 px** 的画框，在 `Design > Layout guide` 点 **+**，点网格设置图标，把 `Grid` 切到 `Columns`。类型选拉伸 **Stretch**，栏数 **Count 12**、边距 **Margin 72**、槽宽 **Gutter 24**。
2. 将画框的直接子层「内容区」吸附到第 **1–8** 栏。每栏宽 **86 px**，设 **X 72、W 856**（8 × 86 + 7 × 24）。在 `Position > Constraints` 选左右约束 **Left and right** 和顶部约束 **Top**。侧栏对齐第 **9–12** 栏，设 **X 952、W 416**，约束相同。

![十二栏栅格中内容区占八栏，侧栏占四栏](./assets/desktop.svg)

3. 用移动工具 **V** 把外框拉到宽 **1200 px**，内容区应缩为 **696 px**。拉伸栅格按最近的栏定位，固定栅格则按画框边缘定位。
4. 按 **Cmd+D**（Windows **Ctrl+D**）复制画框。改宽 **390**，把栅格改为 **4** 栏、边距 **16**、槽宽 **16**。将内容区重新对齐到四栏两端，设 **X 16、W 358**，把侧栏移到内容区下方。
5. 按 **Shift+G**（Windows **Shift+G**）显隐栅格，或按 **Cmd+K**（Windows **Ctrl+K**）在快捷操作中搜 `Show or hide layout guide`。

![手机断点下两个区块上下排布，左右各留 16 px](./assets/mobile.svg)
