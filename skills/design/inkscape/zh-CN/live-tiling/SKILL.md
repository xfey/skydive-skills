---
name: inkscape-live-tiling
title: "平铺间隙与变换插值"
description: "用偏移、旋转和缩放的渐变构造实时矩形重复。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["平铺", "LPE", "X 方向的间隙", "Y 方向的间隙", "偏移"]
sources:
  - title: "Inkscape · 入门指南 · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-tiling.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-tiling.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 平铺间隙与变换插值

用偏移、旋转和缩放的渐变构造实时矩形重复。

1. 在**路径 → 路径效果**添加**平铺**。设置行列数，再指定横纵间隙的单位。

2. 选择按行或列偏移并输入百分比。行偏移 50% 可形成半个宽度的错位。

![平铺间隙与变换插值 · 行列 · 行偏移 · 渐变缩放](./assets/controls.svg)

3. 沿 X、Y 或双轴插值缩放或旋转，使相邻单元逐步变化。旋转对象可能限制缩小间隙的效果。

4. 启用**分割元素**可分别设样式。修改原路径，整个阵列的轮廓随之更新。
