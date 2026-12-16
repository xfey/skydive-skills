---
name: sketchup-offset-divide
title: "偏移轮廓与等分边线"
description: "控制等距轮廓、窄角重叠与边线上的实际分割点。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["偏移", "等分", "重叠", "分段"]
sources:
  - title: "SketchUp · Offsetting a Line from Existing Geometry"
    url: "https://help.sketchup.com/zh-cn/sketchup/offsetting-line-existing-geometry"
  - title: "SketchUp · Dividing, Splitting, and Exploding Lines and Faces"
    url: "https://help.sketchup.com/zh-cn/sketchup/dividing-splitting-and-exploding-lines-and-faces"
  - title: "SketchUp · 默认键盘快捷键"
    url: "https://help.sketchup.com/zh-cn/default-keyboard-shortcuts"
---

# 偏移轮廓与等分边线

**工具 → 偏移**（`F`）沿平面边界生成轮廓。靠近边线单击，移向内侧或外侧，再单击或输入垂距，如 `25mm`。

- 偏移开放折线时，先选至少两条相连且共面的边，再启动偏移并移向所需一侧。端部需另行连接才能闭合。

- 使用偏移工具双击另一面可重复上次距离。狭窄折返处默认消除重叠，点按 **⌘**（Windows **Alt**）保留重叠。

![等距偏移  ·  25 mm · 等分  ·  4 段等长](./assets/controls.svg)

- 右键直边 → **等分**。沿边移动预览，输入 `4` 并确认，将得到四段等长边，内部新增三个端点。

- **等分**会改变边线结构。用**直线**捕捉新端点可继续分割面。若原边必须连续，可改用**卷尺**辅助线定位。
