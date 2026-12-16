---
name: libreoffice-draw-position-rotation
title: "位置、缩放基点与旋转中心"
description: "精确设置对象坐标，移动旋转中心并指定角度。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "位置与大小", "旋转", "基点"]
sources:
  - title: "位置与大小"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/05230000.html"
  - title: "旋转对象"
    url: "https://help.libreoffice.org/latest/zh-CN/text/sdraw/guide/rotate_object.html"
---

# 位置、缩放基点与旋转中心

选中对象，打开`格式 > 位置与大小`（`F4`）输入精确数值。

1. 先选基点再输入 X 和 Y。角落基点将对应角放到指定坐标，中心基点则以对象中点定位。

2. 设置宽高，等比缩放时保持比例。调整尺寸时大小基点固定，对侧随之移动。

![位置 · 大小 · 旋转](./assets/draw-position-rotation.svg)

3. 执行`形状 > 旋转`，拖动中心圆点改变旋转中心，拖角手柄旋转。

4. 按住 `Shift` 可按 15° 步进。精确旋转可在旋转页输入角度和中心坐标。
