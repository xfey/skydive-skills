---
name: inkscape-star-polygon
title: "星形辐条与多边形圆角"
description: "用参数调整径向深度、扭转角与角部曲率。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["星形/多边形工具", "辐条比例", "圆角", "随机化"]
sources:
  - title: "Inkscape · 入门指南 · Stars and Polygons"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/stars-and-polygons.html"
  - title: "Inkscape · 1.4.2 源码 · star-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/star-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 星形辐条与多边形圆角

用参数调整径向深度、扭转角与角部曲率。

1. 用**星形/多边形工具 (Shift+F9)** 切换多边形与星形并输入角数。星形的外顶点与内顶点交替排列。

2. **辐条比例**等于内半径除以外半径。降低比例可加深凹口，横向拖内控制柄可扭转辐条。

![星形辐条与多边形圆角 · 多边形 · 辐条比例 · 圆角](./assets/controls.svg)

3. 拖动内控制柄时按 **Control**（**Ctrl**）消除扭转。按 **Shift** 拖动控制柄改变圆角。

4. **⌥ 拖动**（**Alt+拖动**）调整随机化。将**随机化**和**圆角**归零，恢复规则直边。
