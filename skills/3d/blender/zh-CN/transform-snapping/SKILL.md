---
name: blender-transform-snapping
title: "吸附基准、几何目标与栅格增量"
description: "指定与目标对齐的源点，区分绝对栅格位置与相对步距。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["吸附", "吸附基准", "栅格", "顶点"]
sources:
  - title: "Blender 4.5 · 吸附"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/3dview/controls/snapping.html"
  - title: "Blender 4.5 · 吸附"
    url: "https://docs.blender.org/manual/zh-hans/4.5/scene_layout/object/editing/snap.html"
---

# 吸附基准、几何目标与栅格增量

基准来自移动中的选区，目标来自指针下的几何或栅格。

- 3D 视图顶栏用 **Shift+Tab** 切换磁铁，**G、R、S** 操作中按住 **Ctrl** 临时反转开关。**Ctrl+Shift+Tab** 打开吸附设置。

- 在 **吸附基准** 选 **活动项** 使用活动物体原点或活动网格元素，**中心** 使用轴心点，**最近** 取离目标最近的选中顶点。

- 要临时指定源点，按 **G** 再按 **B**，单击基准点，移到 **顶点** 或 **边** 目标，再单击定位。

![相对步距与绝对栅格落点](./assets/controls.svg)

- **增量** 从原位置起算，**栅格** 使用视图网格。步距 1、起点 X = 0.2 时，沿正 X 的下一格分别为 1.2 和 1。

- 整体贴面选 **面** 并打开 **旋转对齐目标**。编辑模式的 **面投射** 逐点投射，可能改变点间距。
