---
name: inkscape-luminance-mask
title: "亮度蒙版与反向蒙版"
description: "用亮度与透明度控制局部可见程度。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["设置蒙版", "设置反向蒙版", "神奇蒙版", "亮度"]
sources:
  - title: "Inkscape · 入门指南 · Clipping and Masking"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/clipping-and-masking.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-powermask.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-powermask.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 亮度蒙版与反向蒙版

用亮度与透明度控制局部可见程度。

1. 将蒙版放在目标上方并选中两者。执行**对象 → 蒙版 → 设置蒙版**。多件内容共用一个蒙版时先将下层内容组成群组。

2. 亮度蒙版中，不透明白色显示，黑色隐藏，灰色部分显示。透明通道值与亮度相乘，全透明区域隐藏目标。

![亮度蒙版与反向蒙版 · 亮度 · 蒙版结果 · 反向蒙版](./assets/controls.svg)

3. 用白到黑的渐变实现连续淡出。裁剪只取几何轮廓，同一渐变放在裁剪图形中仍产生硬边。

4. 选**设置反向蒙版(LPE)** 反转效果。在路径效果中编辑**神奇蒙版**，或用**对象 → 蒙版 → 释放蒙版**恢复蒙版对象。
