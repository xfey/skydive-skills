---
name: sketchup-surface-edges
title: "隐藏、柔化与平滑边线"
description: "分别控制折线显示、曲面整体选择和法线插值。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["柔化边线", "平滑法线", "橡皮擦", "隐藏的几何图形"]
sources:
  - title: "SketchUp · Softening, Smoothing, and Hiding Geometry"
    url: "https://help.sketchup.com/zh-cn/sketchup/softening-smoothing-and-hiding-geometry"
  - title: "SketchUp · 绘图基础和概念简介"
    url: "https://help.sketchup.com/zh-cn/sketchup/introducing-drawing-basics-and-concepts"
  - title: "SketchUp · 速查卡"
    url: "https://help.sketchup.com/zh-cn/quick-reference-cards"
---

# 隐藏、柔化与平滑边线

**工具 → 橡皮擦**（`E`）默认删除边及依赖它的面。配合 **Shift** 可隐藏线条，保留两侧的面，仍能分别选择。

- 点按 **⌥**（Windows **Ctrl**）切换柔化和平滑模式。柔和边线让相邻面片可作为曲面整体选择，平滑则使两侧明暗连续过渡。

- 打开**视图 → 隐藏的几何图形**查看各面片。用橡皮擦的取消柔化模式划过这些边。2026 Mac 速查卡标为 **⇧⌥**（Windows **Alt**），状态栏提示 **⌘** 的版本用该键。仅隐藏的线可右键**取消隐藏**。

![隐藏  ·  分别选面 · 柔化  ·  整体选面](./assets/controls.svg)

- 对选区右键**柔化/平滑边线**，或打开**窗口 → 柔化边线**（Windows **窗口 → 默认面板 → 柔化边线**）。

- 调高**法线间夹角**可纳入更陡的接缝。阈值为 20° 时可柔化 15° 的面片过渡，保留 90° 转角。

- 取消**平滑法线**可保留分面明暗。勾选**柔化共面**可纳入平面内的分割边。重新显示隐藏几何即可编辑这些边。
