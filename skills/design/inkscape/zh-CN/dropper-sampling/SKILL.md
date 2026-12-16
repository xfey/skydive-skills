---
name: inkscape-dropper-sampling
title: "吸管取样与透明度传递"
description: "采样单个像素、区域均值，或向其他对象传递选中颜色。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["吸管工具", "拾取", "指定", "透明通道"]
sources:
  - title: "Inkscape · 入门指南 · Copying a Color"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/copying-a-color.html"
  - title: "Inkscape · 1.4.2 源码 · dropper-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/dropper-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 吸管取样与透明度传递

采样单个像素、区域均值，或向其他对象传递选中颜色。

1. 选中接收对象，按 **D** 启用**吸管工具**。单击设置填充，**Shift 单击**设置描边。

2. 在来源处拖出圆形以计算圈内像素均值。按 **⌥**（**Alt**）反转采样的 RGB 通道。

![吸管取样与透明度传递 · 像素取样 · 区域均值 · 指定不透明度](./assets/controls.svg)

3. 用**拾取**控制是否采样透明度，用**指定**决定是否把采到的透明度传给目标。可见混合色可能不同于原始透明颜色。

4. 按 **Control** 单击另一对象（**Ctrl+单击**）可把选中颜色传给它。加按 **Shift** 处理描边。
