---
name: sketchup-cad-import
title: "DWG 与 DXF 导入单位、原点与清理"
description: "按需保留坐标关系，控制图层分组、高程与三角分割线。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["DWG", "DXF", "保留绘图原点", "合并共面"]
sources:
  - title: "SketchUp · 导入和导出 CAD 文件"
    url: "https://help.sketchup.com/zh-cn/sketchup/importing-and-exporting-cad-files"
  - title: "SketchUp · 缩放模型或模型部分"
    url: "https://help.sketchup.com/zh-cn/sketchup/scaling-your-model-or-parts-your-model"
  - title: "SketchUp · 导入已进行地理定位的内容"
    url: "https://help.sketchup.com/zh-cn/sketchup/importing-preexisting-terrain-sketchup-and-geolocate-model"
---

# DWG 与 DXF 导入单位、原点与清理

**文件 → 导入**选择 **AutoCAD 文件（DWG/DXF）→ 选项**。在**比例**下指定原图单位。原图每单位表示一毫米时，即便 SKP 用米，也要选毫米。

- 勾选**保留绘图原点**可叠合多份同坐标图。测绘坐标过远造成裁切或导航不准时，取消勾选，让图形靠近 SketchUp 原点。

- **按组导入图层**把源图层分成容器。**展平导入线条**将 Z 归零，适合高程略有误差的平面图。导入有高差的等高线时关闭。

![保留原点  ·  统一基准 · 合并共面](./assets/controls.svg)

- **合并共面**去除平面内部的三角分割线。**让所有面保持一致的方向**统一相邻面朝向。开放的平面轮廓仍需另行封闭。

- 有**填充 → 无**时可跳过密集填充线。导入后按 `T` 测量已知跨度。若相差 25.4 倍，检查英寸与毫米是否混用。

- 描图前将导入几何单独成组。若只有该图比例错误，可修正单位后重新导入，或进入群组用卷尺校准。
