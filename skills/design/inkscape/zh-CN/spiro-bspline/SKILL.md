---
name: inkscape-spiro-bspline
title: "螺线与 B 样条构造"
description: "选择穿过控制点的曲线或由控制多边形拟合的曲线。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["钢笔工具", "螺线", "B 样条", "控制多边形"]
sources:
  - title: "Inkscape · 入门指南 · The Pen Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/pen-tool.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-bspline.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-bspline.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 螺线与 B 样条构造

选择穿过控制点的曲线或由控制多边形拟合的曲线。

1. 用**钢笔工具 (B)** 选**创建螺线路径**，放置间距适当的点。平滑段穿过这些点，曲率连续变化。

2. **Shift 单击**在平滑段中插入尖角。用 **N** 移动原节点，邻近区段随之变化。

![螺线与 B 样条构造 · 螺线控制点 · B 样条控制多边形 · 尖角转折](./assets/controls.svg)

3. 选**创建 B 样条路径**生成控制多边形。中间点牵引曲线，结果不一定经过这些点。

4. 在**路径 → 路径效果**中修改实时拟合。B 样条模式下按 **Control**（**Ctrl**）可按效果设定的步长调整柄。
