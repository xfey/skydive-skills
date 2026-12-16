---
name: sketch-grid-layout
title: "方格网与分栏布局"
description: "设置网格间距，计算跨栏宽度，在顶层框架上切换吸附基准。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["网格", "布局设置", "栏间距", "吸附"]
sources:
  - title: "The Canvas"
    url: "https://www.sketch.com/docs/interface-and-settings/the-mac-app-interface/the-canvas/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# 方格网与分栏布局

在 **View → Canvas → Grid Settings**（⌃⌘G）设置方格网。同一菜单的 **Layout Settings…**（⌃⌘L）用于设置分栏与行。

- 多选顶层框架可统一改网格。画布没有框架时，网格直接作用于画布。

- 在 **Grid Settings** 设单元格大小、粗线间隔和颜色。每格 8 点，每 4 格加粗，就能读出 32 点的大格。用 **⌃G** 切换显示。

![四栏各宽 72 点，栏间留出三段 16 点空隙](./assets/grid-layout.svg)

- 在 **Layout Settings…** 设栏数、栏宽与栏间距。4 栏各宽 72，加上 3 个 16 的间距，总宽 336 点。跨两栏占 160 点。

- 用 **⌃L** 单独切换布局网格。布局网格参与吸附时，图层优先对齐网格，忽略智能参考线。

- 移动时按住 **⌃** 可临时取消吸附。静止时按住 **Space** 可暂时隐藏参考线、网格和选区手柄。
