---
name: fusion-loft-continuity
title: "放样截面顺序、轨道与端部连续性"
description: "用边界轨道或中心线连接有序截面，并设置 G0、G1 或 G2 端部过渡。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["放样", "轨道", "中心线", "连续性"]
sources:
  - title: "Autodesk Fusion · 对实体放样"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-LOFT-SOLID.htm"
  - title: "Autodesk Fusion · 放样参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-EC6CECCD-55C1-4B08-95E4-5B1EEDE78D07.htm"
  - title: "Autodesk Fusion · 放样参考（曲面）"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Patch/files/SFC-REF-LOFT-DLG.htm"
---

# 放样截面顺序、轨道与端部连续性

选择**设计 → 实体 → 创建 → 放样**。沿过渡方向依次选择至少两个截面。预览折返时使用**重排序**。

- 比较闭合截面周围的对应点。先对齐截面之间的连接，再添加引导，避免放样在轮廓之间扭转。

- **轨道**控制截面之间的边界。每条轨道必须与所有截面相交，并到达首末截面。多段轨道应保持切向连续。

![公共边界的连续性](./assets/controls.svg)

- **中心线**使用一条路径，像扫掠一样控制中间截面朝向。它可以穿过轮廓内部，无须接触轮廓边。

- **自由**不限制端部方向，允许出现 G0 折角。**方向**指定相对草图平面的角度。实体边或面处选**相切**得到 G1，选**平滑**得到 G2。
