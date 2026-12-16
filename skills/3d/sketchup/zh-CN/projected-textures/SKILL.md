---
name: sketchup-projected-textures
title: "曲面与地形的投影纹理"
description: "将同一平面贴图投向多个面片，保持图案跨面连续。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["投影纹理", "颜料桶", "地形", "贴图"]
sources:
  - title: "SketchUp · 材质、纹理和环境"
    url: "https://help.sketchup.com/zh-cn/sketchup/adding-colors-and-textures-materials"
  - title: "SketchUp · Positioning Textures"
    url: "https://help.sketchup.com/zh-cn/sketchup/positioning-textures"
  - title: "SketchUp · Importing and Using 2D Images"
    url: "https://help.sketchup.com/zh-cn/sketchup/importing-and-using-2d-images"
---

# 曲面与地形的投影纹理

用**文件 → 导入 → 用作纹理**将图像贴在平面上。地形贴图使用网格上方的水平面，弯曲立面则让源面朝向目标。

- 在源面右键**纹理 → 位置**，确定朝向与覆盖范围。投影沿源面法线传播，倾斜源面会改变每个点的落位。

- 右键源面 → **纹理 → 投影**。按 `B`，配合 **⌘**（Windows **Alt**）从已勾选投影的面取样。先开投影再取样才能带上该映射。

![源平面  ·  法线投射 · 连续曲面贴图](./assets/controls.svg)

- 进入目标群组后，用已取样材质填充柔化曲面。若进入群组时切换了工具，重新激活颜料桶。地形未柔化时一起选中接收面片。若只填充关闭的容器，原本已有材质的面可能保持不变。

- 沿投影方向观察对位。与投影方向近乎平行的侧壁在源面上占宽极小，贴图容易拉长，应另设投影平面。

- 调整对位时重新定位源面贴图，再次取样并填充。删除临时源面后，网格仍会保留映射。
