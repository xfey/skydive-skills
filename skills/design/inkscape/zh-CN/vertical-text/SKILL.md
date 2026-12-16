---
name: inkscape-vertical-text
title: "书写方向与基线间距"
description: "分别设置竖排列序、字形方向与基线间距。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["文本工具", "垂直文本", "字形方向", "基线间距"]
sources:
  - title: "Inkscape · 入门指南 · Writing Text"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/writing-text.html"
  - title: "Inkscape · 1.4.2 源码 · text-toolbar.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/toolbar/text-toolbar.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 书写方向与基线间距

分别设置竖排列序、字形方向与基线间距。

1. 使用**文本工具 (T)** 选中文字对象。在控制栏选择水平文字，或选择从右到左、从左到右的竖排方式。

2. 竖排可选自动字形方向、直立或侧转。统一方向前比较中西文混排时的朝向。

![书写方向与基线间距 · 横排 · 竖排 · 基线间距](./assets/controls.svg)

3. 横排的从左向右或从右向左控制阅读顺序。对齐方式控制文字相对于锚点的位置。两项作用不同。

4. 用相对单位设置基线间距可保持比例，用绝对单位可固定间隔。字号变化会影响相对行距。
