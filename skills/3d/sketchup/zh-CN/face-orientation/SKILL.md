---
name: sketchup-face-orientation
title: "单色检查与面法线"
description: "透过材质检查反面，并从正确的面向外统一朝向。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["单色", "反转面", "统一面方向", "法线"]
sources:
  - title: "SketchUp · Orienting Faces"
    url: "https://help.sketchup.com/zh-cn/3d-warehouse/orienting-faces"
  - title: "SketchUp · Entity Context Menus"
    url: "https://help.sketchup.com/zh-cn/context-menu-items-entities"
  - title: "SketchUp · Face Styles"
    url: "https://help.sketchup.com/zh-cn/face-style"
---

# 单色检查与面法线

**视图 → 面样式 → 单色**显示样式指定的正反面颜色。默认样式常用浅色正面和蓝灰色反面。材质分配仍保留。

- 每个面都有正面法线。闭合外壳的正面应朝实体外侧，孔壁的正面则朝孔内的空腔。

- 进入群组或组件。右键反面 → **反转面**。多选时所有选中面均会反转，包括原本正确的面。

![法线方向不一致 · 从正确面统一方向](./assets/controls.svg)

- 右键一个朝向正确的基准面 → **统一面方向**。SketchUp 沿相邻面传递方向。各个分离外壳和不同编辑层级需分别处理。

- 若统一方向中断，打开**视图 → 隐藏的几何图形**查看交界处。内部隔面可能使一条边连着三个面。清除多余隔面再统一方向。

- 切回**材质贴图**（带纹理阴影，Shaded with Textures）。正反面可有不同材质，导出网格前按需取样并重新填充外侧。
