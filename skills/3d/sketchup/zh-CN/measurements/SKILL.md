---
name: sketchup-measurements
title: "测量框、尺寸与分段输入"
description: "在当前工具中直接指定长度、成对尺寸、角度和段数。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["测量框", "VCB", "矩形", "段数"]
sources:
  - title: "SketchUp · Using the Measurements Box"
    url: "https://help.sketchup.com/zh-cn/using-measurements-box"
  - title: "SketchUp · 绘制基本形状"
    url: "https://help.sketchup.com/zh-cn/sketchup/drawing-basic-shapes"
  - title: "SketchUp · Drawing Arcs"
    url: "https://help.sketchup.com/zh-cn/sketchup/drawing-arcs"
  - title: "SketchUp · 速查卡"
    url: "https://help.sketchup.com/zh-cn/quick-reference-cards"
---

# 测量框、尺寸与分段输入

看右下角的**测量框**（VCB）。启动操作、移动定向，直接键入数值并按 **Return**（Windows **Enter**）。输入时让焦点留在绘图区。

- **直线**（`L`）接受长度。`750` 采用**窗口 → 模型信息 → 单位**中的单位。`750mm` 或 `0.75m` 只对本次输入指定单位。

- **矩形**（`R`）定首角后用 `x,y` 输入两边尺寸。用 **⌥**（Windows **Ctrl**）可从中心起画。向目标象限拖动，再键入 `900mm,600mm`。重输 `,450mm` 只改第二边。小数用逗号的地区通常以 `;` 分隔尺寸。

![矩形  ·  900mm,600mm · 圆弧  ·  弦长与弓高](./assets/controls.svg)

- **绘制 → 形状 → 旋转的矩形**定首边后接受宽度与角度。输入 `900mm,30`，以 30° 设置 900 mm 宽的边。

- **旋转**（`Q`）指定中心和基线后接受度数。开始转动，输入 `30` 转过 30°，输入 `-30` 则反转。也可输入坡度 `3:12`，即升高 3、水平前进 12。

- **圆形**（`C`）定圆心后输入半径。画完立即输入 `24s` 设为 24 边，圆弧画完后也可用该后缀指定段数。

- 切换工具或开始下一个图形之前可重新输入，修正刚才的操作。留意框旁的字段名，尤其是圆弧从弦长切换到弓高时。
