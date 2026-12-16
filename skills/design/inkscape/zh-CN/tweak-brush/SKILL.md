---
name: inkscape-tweak-brush
title: "调整笔刷的范围与保真度"
description: "在选中对象上局部变换或塑造轮廓。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["调整工具", "宽度", "力度", "保真度"]
sources:
  - title: "Inkscape · 入门指南 · The Tweak Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/tweak-tool.html"
  - title: "Inkscape · 1.4.2 源码 · tweak-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/tweak-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 调整笔刷的范围与保真度

在选中对象上局部变换或塑造轮廓。

1. 选中对象后切换到**调整工具 (W)**。选择对象模式，整体移动、缩放或旋转笔刷下的项目。

2. 用**宽度**控制作用范围，用**力度**控制变化速度。多次低力度扫过可逐步累积效果。

![调整笔刷的范围与保真度 · 对象移动 · 推挤轮廓 · 粗糙化](./assets/controls.svg)

3. 路径模式可推挤、收缩或粗糙化局部边缘，可能将图形转成路径。提高**保真度**保留更多细节，也会增加节点。

4. 选颜色模式，仅启用要修改的通道。按住 **Shift** 反转收缩和扩张等有方向的模式。
