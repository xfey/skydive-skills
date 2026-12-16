---
name: sketchup-follow-me
title: "路径跟随、扫掠与旋转成形"
description: "沿连续边扫掠平面或旋转截面，减少小半径处缺面。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["路径跟随", "扫掠", "旋转成形", "缺面"]
sources:
  - title: "SketchUp · Extruding with Follow Me"
    url: "https://help.sketchup.com/zh-cn/sketchup/extruding-follow-me"
  - title: "SketchUp · 缩放模型或模型部分"
    url: "https://help.sketchup.com/zh-cn/sketchup/scaling-your-model-or-parts-your-model"
  - title: "SketchUp · Dividing, Splitting, and Exploding Lines and Faces"
    url: "https://help.sketchup.com/zh-cn/sketchup/dividing-splitting-and-exploding-lines-and-faces"
---

# 路径跟随、扫掠与旋转成形

**工具 → 路径跟随**（跟随路径）使面沿相连边扫掠。截面应垂直于首段路径，截面相对路径的偏移决定成形位置。

- 走完整路径时，按**空格**并配合 **Shift** 仅选路径边。启动路径跟随后单击截面。断点会中断路径，分叉则使路线不明确。

- 局部扫掠时先取消选择，启动路径跟随，拖动截面依次经过各边。让光标沿目标路径移动，到终点松开。

![预选路径 · 绕蓝轴旋转](./assets/controls.svg)

- 旋转成形时，先画一个法线沿旋转轴的圆。在通过轴线的平面绘制封闭半截面。选中圆周，启动路径跟随，单击半截面。

- 圆周段数决定旋转分段。截面应位于轴线一侧。内弯半径太小会引起自相交，即使放大也无法消除。

- 容易缺小面时，把路径和截面一起成组，用**缩放**角点输入 `100` 或 `1000`。进入群组扫掠，退出后分别用 `0.01` 或 `0.001` 缩回。
