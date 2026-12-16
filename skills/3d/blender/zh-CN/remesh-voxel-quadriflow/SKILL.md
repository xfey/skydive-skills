---
name: blender-remesh-voxel-quadriflow
title: "体素重构与 QuadriFlow 网格重构的精度控制"
description: "在均匀体素采样与目标四边面数量之间选择，并按需保留表面属性。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["体素重构", "QuadriFlow", "雕刻模式", "拓扑"]
sources:
  - title: "Blender 4.5 · 重构网格"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/meshes/retopology.html"
  - title: "Blender 4.5 · 重构网格"
    url: "https://docs.blender.org/manual/zh-hans/4.5/sculpt_paint/sculpting/tool_settings/remesh.html"
---

# 体素重构与 QuadriFlow 网格重构的精度控制

两种操作都重建基础拓扑，忽略未应用的修改器。存在多级精度修改器时无法重构。

- 物体模式打开 **物体数据属性 → 重构网格**。选 **体素** 可统一间距并融合相交体积。按 **Ctrl+A → 缩放** 让尺寸更易控制。

- 雕刻模式关闭动态拓扑后按 **R** 预览 **体素大小**，按住 **Shift** 微调，确认后按 **Ctrl+R** 或 **F3 → 体素重构**。

- 体素边长减半，同一表面面数约变为四倍。薄处横向至少留几个体素。**适应性** 大于零可简化平面，也可能引入三角面。

![采样密度与表面走线](./assets/controls.svg)

- 要沿表面走势布置四边面，在物体模式用 **F3 → QuadriFlow 网格重构**。**面** 指定近似面数，**比率** 按原面数折算。改变 **种子** 可调整走线。

- **保留锐边** 与 **保留网格边界** 约束四边面走向。**保留属性** 重投射支持的数据，重排的顶点索引无法继续对应原有形态键。
