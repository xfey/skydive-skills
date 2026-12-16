---
name: inkscape-spiral-controls
title: "螺旋转数与发散度"
description: "控制相邻圈距并从内端截短螺旋。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["螺旋工具", "转数", "发散度", "内径"]
sources:
  - title: "Inkscape · 入门指南 · Spirals"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/spirals.html"
  - title: "Inkscape · 1.4.2 源码 · spiral-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/spiral-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 螺旋转数与发散度

控制相邻圈距并从内端截短螺旋。

1. 选择**螺旋工具 (I)** 向外拖动。用**转数**指定圈数，也可输入小数。

2. 发散度为 **1** 时径向间距均匀。大于 1 时中心更密，小于 1 时外圈更密。

![螺旋转数与发散度 · 均匀间距 · 发散度 · 内径](./assets/controls.svg)

3. 增大**内径**可略去曲线起始部分。拖内控制柄从内端卷入或展开。

4. 拖外控制柄增加圈数。按 **Shift** 拖动外柄可保持圈数不变，同时缩放和旋转。
