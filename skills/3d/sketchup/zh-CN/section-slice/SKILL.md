---
name: sketchup-section-slice
title: "剖面填充、切片边线与 CAD 投影"
description: "排查剖切轮廓缺口，区分实时显示、生成边线和剖面文件。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["剖面填充", "从切片创建群组", "剖面切片", "DWG"]
sources:
  - title: "SketchUp · Creating and Using Section Planes"
    url: "https://help.sketchup.com/zh-cn/sketchup/slicing-model-peer-inside"
  - title: "SketchUp · Customizing Modeling Settings to Complement a Style"
    url: "https://help.sketchup.com/zh-cn/sketchup/customizing-modeling-settings-complement-style"
  - title: "SketchUp · Creating and Editing a Style"
    url: "https://help.sketchup.com/zh-cn/sketchup/creating-and-editing-style"
---

# 剖面填充、切片边线与 CAD 投影

**样式 → 编辑 → 建模设置 → 剖面填充**给闭合剖面着色。单击色块更改填充色，用**剖切线宽度**控制边界粗细。

- 轮廓须在同一群组或组件层级内闭合。相邻群组中的边看似相接，也可能无法围成可填充区域。

- 右键剖面 → **排查剖面填充问题**。红圈标出不完整的边界。修补源几何体上的洞口，再更新样式供复用。

![轮廓断开  ·  无填充 · 闭合截面  ·  保留内孔](./assets/controls.svg)

- **从切片创建群组**在当前剖面生成交线群组。在**大纲**中找到它并移开。之后移动剖面，已生成的边线留在原处。

- 要单独出图，选中剖面 → **文件 → 导出 → 剖面切片**。选择 DWG 或 DXF，在**选项**设置图形比例和线条。

- **真实剖面**（正投影）正对切片输出。**屏幕投影**跟随相机，斜视时导出的轮廓会缩短。
