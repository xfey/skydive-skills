---
name: rhino-surface-blends
title: "混接曲面连续性、凸度与断面对齐"
description: "用可编辑的断面连接两条曲面边缘，分别控制两侧连续性。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["BlendSrf", "Zebra", "端部影响", "加入断面"]
sources:
  - title: "McNeel · Rhino 8 · BlendSrf"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/blendsrf.htm"
  - title: "McNeel · Rhino 8 · Zebra"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/zebra.htm"
---

# 混接曲面连续性、凸度与断面对齐

**曲面 → 混接曲面** `_BlendSrf` 新建过渡面填补间隙。在两条边缘的对应端附近点选。

- 一侧有多条边时用**连锁边缘**。封闭边要对齐接缝点，箭头不一致时用**反转**。

- 两侧分别设 G0 位置、G1 正切、G2 曲率、G3 或 G4。滑杆调节端部影响范围，**锁定**使两侧按原有关系联动。

![混接曲面连续性、凸度与断面对齐 · 端部影响 / 加入断面](./assets/controls.svg)

- 在急弯处**加入断面**。按 Shift 对称拖动，按 ⌥（Windows 用 Alt）拖动可改变断面与边缘夹角。**平面断面**使各断面成为与指定方向平行的平面曲线。

- **内部断面**把边缘中间的断面也纳入计算。用**斑马纹** `_Zebra` 观察整个过渡，尤其是手动断面之间的区域。
