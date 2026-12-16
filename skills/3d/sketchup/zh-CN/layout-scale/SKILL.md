---
name: sketchup-layout-scale
title: "LayOut 视口场景、比例与裁切"
description: "将视口关联到指定场景，设置正投影比例并保持比例裁图。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["LayOut", "视口", "保留比例", "剪切蒙版"]
sources:
  - title: "LayOut · Selecting Scenes"
    url: "https://help.sketchup.com/zh-cn/layout/selecting-scenes"
  - title: "LayOut · Perspective and Scale"
    url: "https://help.sketchup.com/zh-cn/layout/perspective-and-scale"
  - title: "LayOut · Making a Clipping Mask"
    url: "https://help.sketchup.com/zh-cn/layout/making-clipping-mask"
---

# LayOut 视口场景、比例与裁切

单击选中视口 → **SketchUp 模型 → 视口 → 场景**。选择已命名场景，或右键**场景**。修改 SKP 后仍可复用同一机位。

- 在**相机**中选标准视图并启用**正交**（Ortho）切至平行投影。透视中投影大小随深度变化，无法设统一图纸比例。

- 选择**比例**预设或**自定义**。1:50 时，模型的 5 m 在纸面占 100 mm。平面图用顶视图，使水平长度平行于纸面。

![1:50  ·  原始边框 · 保持比例  ·  缩小边框](./assets/controls.svg)

- 拖框控点前启用**调整大小时保留比例**（Preserve Scale）。改变边框只调整固定比例下的可见范围。关闭时，调整边框可能改变视图比例。

- 双击进入视口平移。局部相机调整会覆盖场景机位。用相机重置控件恢复场景视角，再核对图纸比例。

- 不规则裁切时，在视口上方放置闭合 LayOut 图形。同时选中两者，右键**创建剪切蒙版**。**释放剪切蒙版**恢复完整边框。
