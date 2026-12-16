---
name: gimp-fuzzy-by-color
title: "模糊选择与按颜色选择"
description: "控制颜色容差、连通性和取样来源。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["模糊选择", "按颜色选择", "阈值", "位样合并", "选区路径"]
sources:
  - title: "GIMP 3.0 — Fuzzy Selection (Magic wand)"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-fuzzy-select.html"
  - title: "GIMP 3.0 — Select By Color"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-by-color-select.html"
---

# 模糊选择与按颜色选择

模糊选择从种子点向外扩展，按颜色选择可找到彼此分离的相似区域。

`工具 > 选择工具 > 模糊选择`，快捷键 **U**

1. 点击代表性像素，松开前向右或下拖提高阈值，向左或上拖降低阈值。
2. 让角点连通时启用对角邻接，关闭后仅在角上接触的像素不会连成一片。
3. 选择比较分量。按色相比较可跨越亮度差异选取同类颜色。

![连通区域 · 全部匹配 · 容差](./assets/diagram.svg)

4. 切到`工具 > 选择工具 > 按颜色选择`（**Shift+O**）以包含分散的匹配区域。
5. 打开**位样合并**按可见合成取样，关闭则只看当前图层。目标图层仍保持选中。
