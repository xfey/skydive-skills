---
name: blender-subdivision-holding-loops
title: "表面细分的支撑线间距、滑移与布线"
description: "用局部环线间距控制 Catmull-Clark 曲率，将极点移出急转区域。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["表面细分", "细分表面", "硬表面", "卡线", "布线"]
sources:
  - title: "Blender 4.5 · 表面细分修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/modifiers/generate/subdivision_surface.html"
  - title: "Blender 4.5 · 环切并滑移"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/meshes/editing/edge/loopcut_slide.html"
  - title: "CrossMind · Bilibili 课程笔记《7天入门Blender》 — Day 3 修改器"
    url: "https://github.com/1DoubleHelix/7day-blender-practice"
---

# 表面细分的支撑线间距、滑移与布线

提高层级会细化同一极限曲面，缩小支撑线间距则会改变曲面形状。

- 从封闭的四边面外壳开始。在物体模式按 **Ctrl+A → 缩放**（macOS 和 Windows 相同），使相同偏移量产生等宽圆角。

- 在`修改器 → 添加修改器`搜索 **表面细分**。选 **Catmull-Clark**，视图和渲染层级都设 **2**，开启编辑模式显示。

- 编辑模式悬停边，按 **Ctrl+R** 或 **F3 → 环切并滑移**。单击开始滑移，再单击确认，右击可居中。

![圆角剖面 · 间距大，过渡宽 · 两侧加线，圆角收紧](./assets/setup-corner.svg)

- 在转折两侧各放一条支撑线。遇到多边面导致环切中断时，选面按 **I** 内插出边界。

- 用 **Option+单击**（Windows **Alt+单击**）选中支撑线，按 **G G** 向外滑开可拓宽反光带。两侧一起调，截面更圆。

- 若环切停在三角面或多边面处，把四边面带引到平面上再收线。关闭 **优化显示**，检查夹痕附近的细分网格。

![边框布线 · 四边面带连续绕行 · 极点留在平面](./assets/result-loops.svg)
