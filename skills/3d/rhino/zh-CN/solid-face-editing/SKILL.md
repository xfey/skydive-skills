---
name: rhino-solid-face-editing
title: "实体控制点、移动面与线切割深度"
description: "通过边缘端点、整个面或切割轮廓修改多重曲面。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["SolidPtOn", "MoveFace", "WireCut", "打开点", "将面移动", "线切割"]
sources:
  - title: "McNeel · Rhino 8 · PointsOn"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/pointson.htm"
  - title: "McNeel · Rhino 8 · MoveFace"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/moveface.htm"
  - title: "McNeel · Rhino 8 · WireCut"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/wirecut.htm"
---

# 实体控制点、移动面与线切割深度

用**实体 → 实体编辑工具**局部修改组合后的多重曲面。

- **打开点** `_SolidPtOn` 可显示封闭实体边缘的端点控制柄。移动一点可改变多个相邻面，选一整排可一起移动边界。

- **将面移动** `_MoveFace` 同时调整相邻面。用**法线**垂直移动或**至边界**指定终止位置。相邻面为平面或可沿移动方向延伸时较适合。

![实体控制点、移动面与线切割深度 · 打开点 / 将面移动 / 线切割](./assets/controls.svg)

- **线切割** `_WireCut` 先选切割曲线，结束选择后指定多重曲面。指定方向和深度，或按 Enter 切穿。

- 开放切割曲线还要指定第二个深度。点选切除部分，**反转**可换侧，**全部保留**则得到各个分件。
