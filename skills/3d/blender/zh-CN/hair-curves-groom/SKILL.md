---
name: blender-hair-curves-groom
title: "毛发曲线的表面附着、梳理与插值"
description: "在雕刻模式梳理稀疏引导曲线，再按表面 UV 插值加密并聚束。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["毛发曲线", "空白毛发", "插值毛发曲线", "束发曲线"]
sources:
  - title: "Blender 4.5 · 曲线基本体"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/curves_new/primitives.html"
  - title: "Blender 4.5 · 简介"
    url: "https://docs.blender.org/manual/zh-hans/4.5/sculpt_paint/curves_sculpting/introduction.html"
  - title: "Blender 4.5 · 插值毛发曲线"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/hair/generation/interpolate_hair_curves.html"
  - title: "Blender 4.5 · 束发曲线"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/hair/guides/clump_hair_curves.html"
---

# 毛发曲线的表面附着、梳理与插值

发根通过表面 UV 坐标定位，重叠孤岛可能让发根在形变后附着到另一片表面。

- 物体模式选有 UV 的网格。**Shift+A → 曲线 → 空白毛发** 会指定表面，建立父子关系并添加表面形变。

- 选曲线进 **雕刻模式**。用 **添加** 放置引导曲线，**密度** 控制根部间距，**梳理** 调方向。**1 / 2** 切换点与曲线选择。

- 在 **添加修改器** 搜 **插值毛发曲线**，指定 **表面** 和 **表面UV映射**。提高密度增加生成发丝，原始引导曲线仍可稀疏编辑。

![引导密度与束发](./assets/controls.svg)

- 若插值排在 **在表面上变形曲线** 之前，开启 **表面静置位置**。插值之后添加 **束发曲线** 将生成发丝聚拢。

- 雕刻模式下，拓扑未变时用 **曲线 → 吸附至形变表面**。拓扑已变则用 **吸附至最近表面** 重新定位发根。
