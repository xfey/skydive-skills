---
name: rhino-blend-curves
title: "可调式混接曲线与端部控制杆"
description: "在两端分别指定 G0 至 G4 连续性，插入过渡曲线。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["BlendCrv", "CurvatureGraph", "正切", "曲率", "连续性"]
sources:
  - title: "McNeel · Rhino 8 · BlendCrv"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/blendcrv.htm"
  - title: "McNeel · Rhino 8 · Curvature"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/curvature.htm"
---

# 可调式混接曲线与端部控制杆

**曲线 → 混接曲线 → 可调式混接曲线** `_BlendCrv` 在两条参考线之间生成连接段。

- 靠近所需端部点选两条曲线。用**混接起点 → 指定点**从内部起接。**反转 1 / 2** 改变相应端的衔接方向。

- 两端分别指定连续性。位置、正切、曲率对应 G0、G1 和 G2，G3 与 G4 还约束更高阶的曲率变化。

![可调式混接曲线与端部控制杆 · 独立调整 / Shift 对称](./assets/controls.svg)

- 拖控制杆调整弯曲分布，按 Shift 对称编辑。打开**显示曲率图形**观察控制杆过短是否产生局部峰值。

- **修剪**去除衔接点外的输入段，**组合**连接结果。用**打开曲率图形** `_CurvatureGraph` 对比整条曲线两处接点。
