---
name: inkscape-trace-centerline
title: "中心线白描与路径清理"
description: "把线稿转为描边路径，比较开放端点与轮廓白描。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["白描位图", "中心线白描", "自动白描", "错误阈值"]
sources:
  - title: "Inkscape · 入门指南 · Tracing an Image"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/tracing-an-image.html"
  - title: "Inkscape · 1.4.2 源码 · tracedialog.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/tracedialog.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 中心线白描与路径清理

把线稿转为描边路径，比较开放端点与轮廓白描。

1. 选中位图，按 **⇧⌥B**（**Shift+Alt+B**）打开**路径 → 白描位图**。在**单次扫描**中选**中心线白描(自动白描)**。

2. 笔画中心明确时用此模式。普通亮度白描会沿两条外缘走线，中心线则可能在交叉处产生分支或端点。

![中心线白描与路径清理 · 位图笔画 · 轮廓白描 · 中心线](./assets/controls.svg)

3. 调整滤镜迭代使输入平滑，用错误阈值权衡细节与曲线简洁度。过度平滑可能使邻近特征相连。

4. 应用后按 **N** 检查开放端点。选中两端，按 **Shift+J** 合并，或用 **⌥J**（**Alt+J**）跨接，再调整描边宽度。
