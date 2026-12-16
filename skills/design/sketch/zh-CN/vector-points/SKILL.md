---
name: sketch-vector-points
title: "矢量锚点类型与独立圆角"
description: "控制贝塞尔手柄对称性，拆分切线并单独调整直线锚点的圆角。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["镜像", "非对称", "断开", "贝塞尔", "圆角"]
sources:
  - title: "Vector editing"
    url: "https://www.sketch.com/docs/designing/vector-editing/"
  - title: "Editing shapes"
    url: "https://www.sketch.com/docs/designing/shapes/editing-shapes/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# 矢量锚点类型与独立圆角

双击形状或按 **Return** 进入矢量编辑。**Tab** 和 **⇧Tab** 前后切换锚点，按住 **⇧** 点选多个点，按住 **⌥** 显示手柄。

- **1 · Straight** 移除手柄。在 **Inspector → Corners · Selected Point → Corner radius** 逐点输入圆角半径，或用 **Toggle maximum corner radius** 取最大值。

- **2 · Mirror angle and length**（Mirrored）保持两侧手柄反向等长。双击锚点可在此模式与 Straight 间切换。

![四种锚点模式下手柄的长度与方向关系](./assets/vector-points.svg)

- **3 · Independent**（Disconnected）允许分别改角度和长度。按 **⌘** 拖手柄即可断开联动，选中末端按 **Delete** 可移除此手柄。

- **4 · Mirror angle**（Asymmetric）两侧共切线但长度可不同。按 **⇧** 拖末端可锁定角度调长度。

- 按 **⇧** 点击线段插入中点。按 **⌘** 拖线段本身可弯曲路径，并在两端生成手柄。
