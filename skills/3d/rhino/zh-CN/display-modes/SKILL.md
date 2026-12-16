---
name: rhino-display-modes
title: "工作视窗显示模式与可见性控制"
description: "在建模、材质与线稿视图之间切换并自定义边缘显示。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["SetDisplayMode", "著色模式", "渲染模式", "极地模式", "工程图模式", "单色模式", "钢笔模式"]
sources:
  - title: "McNeel · Rhino 8 · 视图显示模式选项"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/options/view_displaymode_options.htm"
  - title: "McNeel · Rhino 8 · 极地显示模式选项"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/options/view_displaymodes_arctic.htm"
  - title: "McNeel · Rhino 8 · 工程图显示模式选项"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/options/view_displaymodes_technical.htm"
---

# 工作视窗显示模式与可见性控制

在工作视窗标题菜单选择显示模式。用**设置显示模式** `_SetDisplayMode` 指定当前或所有工作视窗。

- 用 ⌥⌘+W（Windows 用 Ctrl+Alt+W）切至**线框模式**透视表面。用 ⌥⌘+S（Windows 用 Ctrl+Alt+S）切至**著色模式**，按图层颜色显示不透明面。

- 用 ⌥⌘+R（Windows 用 Ctrl+Alt+R）在**渲染模式**预览材质。**光线跟踪**逐步细化渲染，**极地模式**以白色表面和柔和接触阴影显示体形。

![工作视窗显示模式与可见性控制 · 线框模式 / 著色模式 / 工程图模式](./assets/controls.svg)

- **工程图模式**以虚线表示被遮挡特征。**钢笔模式**模拟纸面黑线。**单色模式**用灰度着色配黑色轮廓和边缘。

- 在设置中的**视图 → 显示模式**（Windows 用**工具 → 选项 → 视图 → 显示模式**）复制模式，再调整结构线、正切接缝、网格线与细分锐边的可见性。
