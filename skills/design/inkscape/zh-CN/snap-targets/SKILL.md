---
name: inkscape-snap-targets
title: "吸附来源与目标"
description: "选择参与吸附的几何点，排除相互干扰的候选目标。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["吸附", "边界框", "尖端节点", "平滑节点", "对齐吸附"]
sources:
  - title: "Inkscape · 入门指南 · The User Interface"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/interface.html"
  - title: "Inkscape · 1.4.2 源码 · modifiers.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/modifiers.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 吸附来源与目标

选择参与吸附的几何点，排除相互干扰的候选目标。

1. 按 **%** 切换吸附总开关。展开磁铁菜单并切换到高级控件，显示各个目标。

2. 排版时启用边界框，选择顶点、边缘或中心。编辑轮廓时启用节点，分别选择尖端节点、平滑节点或路径交叉点。

![吸附来源与目标 · 边界框顶点 · 平滑节点 · 对齐辅助线](./assets/controls.svg)

3. 按需开启网格、参考线、页面边框或旋转中心。通过吸附指示识别移动点和目标。

4. 对齐吸附会从附近对象延伸出辅助线，隔开一段距离也能对齐。移动过程中按住 **Shift** 临时停用吸附。
