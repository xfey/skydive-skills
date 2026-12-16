---
name: rhino-loft-seams
title: "放样接缝、型式与断面逼近"
description: "对齐断面方向，控制放样曲面的插值与控制点结构。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Loft", "放样", "接缝", "重建点数", "重新逼近公差"]
sources:
  - title: "McNeel · Rhino 8 · Loft"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/loft.htm"
---

# 放样接缝、型式与断面逼近

用**曲面 → 放样** `_Loft`，按经过顺序选断面。开放曲线要靠近同侧端点选取。

- 封闭断面要把接缝标记拖至对应侧。**反转**可调换箭头方向，**锁定到节点**限制接缝只能移到节点上。

- **法线**（Normal）使过渡较均衡。**松弛**按断面控制点布置曲面，未必穿过原线。**紧绷**在转角更贴近断面。

![放样接缝、型式与断面逼近 · 接缝错位 / 接缝对齐](./assets/controls.svg)

- **平直区段**用直线连接相邻断面。至少三个断面时，**封闭放样**可从末断面接回首断面，与断面自身是否封闭无关。

- **不要简化**保留断面结构，**重建点数**统一各断面点数，**重新逼近公差**按模型单位控制逼近误差。
