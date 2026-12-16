---
name: kicad-footprint-placement
title: "封装移动、拖动、旋转与翻转"
description: "选择定位基准，掌握已布线封装移位时走线的变化。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "移动", "拖动", "旋转", "翻转"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 放置和移动封装"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#placing_and_moving_footprints"
  - title: "KiCad 9.0 · PCB 编辑器 · 编辑封装"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#board-editing-footprints"
  - title: "KiCad 9.0 · PCB 编辑器 · 修改布线"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#modifying-tracks"
---

# 封装移动、拖动、旋转与翻转

在 PCB 编辑器指向封装或用**封装**筛选器选中它。按 **E** 设置精确位置、方向及所在面。

- 按 **M** 拾取封装。放置时以光标附着点捕捉。原走线留在原处，飞线随之更新。

- **D** 拖动终止在焊盘原点的走线。穿过焊盘或终止在偏心位置的走线可能留在原处。拖动封装会高亮碰撞，不会推挤障碍物。

![移动 M、拖动 D、翻转 F](./assets/controls.svg)

- **R** 逆时针旋转，**Shift+R** 顺时针旋转。默认步长为 90°，可在 PCB 编辑偏好设置中调整。

- 按 **F** 翻到另一面，同时切换配对铜层与技术层。放置前核对新方向的一脚位置。
