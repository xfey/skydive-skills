---
name: rhino-subd-form
title: "细分控制网、多管相交与镜面对称"
description: "设置初始拓扑，在编辑光滑极限曲面时保持对称。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["SubDBox", "SubDDisplayToggle", "MultiPipe", "Reflect", "RemoveSymmetry", "平坦", "平滑"]
sources:
  - title: "McNeel · Rhino 8 · SubDBox"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/subdprimitives.htm"
  - title: "McNeel · Rhino 8 · SubDDisplayToggle"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/subddisplaytoggle.htm"
  - title: "McNeel · Rhino 8 · MultiPipe"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/multipipe.htm"
  - title: "McNeel · Rhino 8 · Reflect"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/subd_symmetry_commands.htm"
---

# 细分控制网、多管相交与镜面对称

用**细分 → 基础物件 → 立方体** `_SubDBox`。定底面与高度前设置 X、Y、Z 数量，增加分段可提供更多可编辑回路。

- 按 **Tab**（**细分显示切换** `_SubDDisplayToggle`）切换所有细分物件的平坦与平滑显示。指定方向时 Tab 锁定方向，改用工具列切换显示。

- **细分 → 多管相交** `_MultiPipe` 使用相交曲线。**半径**指定管道近似半径，**加盖**封闭开口，**分支**控制交点间分段，曲线输入建议用 0。

![细分控制网、多管相交与镜面对称 · 平坦 / 平滑 / 镜面对称](./assets/controls.svg)

- **镜面对称** `_Reflect` 选取细分物件后用两点定对称平面。箭头指向保留侧，**反转**可换侧，靠近平面的顶点会移至平面。

- 编辑保留侧时另一侧同步更新。用**移除对称** `_RemoveSymmetry` 保留现有形状，之后两侧可独立修改。
