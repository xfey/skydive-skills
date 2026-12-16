---
name: rhino-subd-bridge-stitch
title: "桥接面带与缝合位置"
description: "为等边数边界增加连接面，或把成对元素移到同一位置。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Bridge", "Stitch", "细分物件", "边缘循环", "调整对齐"]
sources:
  - title: "McNeel · Rhino 8 · Bridge"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/bridge.htm"
  - title: "McNeel · Rhino 8 · Stitch"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/stitch.htm"
---

# 桥接面带与缝合位置

网格与细分物件都要先看两条边链的边数。相同边数才能逐边配对。

- 用**桥接** `_Bridge` 选择第一条外露边链或一组面，按 Enter 后再选第二组。双击边可沿回路选择。

- 点击桥接端点调整边链方向。封闭回路可移动接缝位置，使连接边不交叉。

![桥接面带与缝合位置 · 桥接 / 缝合 · 平均 / 缝合 · 第一](./assets/controls.svg)

- 增加**分段数**可让桥接更平滑，**平直度**控制弯曲。勾选**组合**连接面带，再用**锐边**形成清晰分界。

- **编辑工具 → 缝合** `_Stitch` 使顶点对或等边数组重合，中间不增加面带。按 Enter 取**平均**，选**第一**或**第二**可固定对应组。
