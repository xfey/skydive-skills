---
name: inkscape-box-perspective
title: "透视长方体与共用消失点"
description: "控制平行轴、纵深与多个长方体的透视关系。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["透视工具", "透视", "消失点", "纵深"]
sources:
  - title: "Inkscape · 入门指南 · 3D-Boxes"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/3d-boxes.html"
  - title: "Inkscape · 1.4.2 源码 · box3d-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/box3d-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 透视长方体与共用消失点

控制平行轴、纵深与多个长方体的透视关系。

1. 用**透视工具 (Shift+F4)** 拖出长方体。绘制期间按 **Shift** 沿第三轴调整纵深。

2. 在工具栏逐轴切换有限与无限消失点。有限时线条汇聚，无限时按指定角度平行延伸。

![透视长方体与共用消失点 · 平行轴 · 消失点 · 长方体纵深](./assets/controls.svg)

3. 拖动消失点会改变所有共用该透视的长方体。按 **Shift** 拖动共用点，分离选中长方体的透视。

4. 用角控制柄改变尺寸。调整透视时保留长方体结构，解散群组会使各面成为独立对象。
