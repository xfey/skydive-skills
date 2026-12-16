---
name: inkscape-calligraphy
title: "书法笔尖与笔画动态"
description: "通过角度、速度与输入压力调整有填充的书法轮廓。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["书法工具", "固定", "细化", "质量"]
sources:
  - title: "Inkscape · 入门指南 · The Calligraphy Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/calligraphy-tool.html"
  - title: "Inkscape · 1.4.2 源码 · calligraphic-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/calligraphic-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 书法笔尖与笔画动态

通过角度、速度与输入压力调整有填充的书法轮廓。

1. 选择**书法工具 (C)**，指定宽度单位并拖绘。结果是有两侧边缘的填充轮廓，普通描边宽度会给它增加外框。

2. 设置笔尖角度并提高**固定**值以保持朝向。固定值为零时角度字段不起作用。

![书法笔尖与笔画动态 · 笔尖角度 · 速度细化 · 抖动](./assets/controls.svg)

3. **细化**为正时快速行笔变细，负值时相反。设备提供压感或倾斜数据时再开启对应输入。

4. 提高**质量**令笔迹滞后于指针。抖动使边缘粗糙，摆动使笔迹左右游移。
