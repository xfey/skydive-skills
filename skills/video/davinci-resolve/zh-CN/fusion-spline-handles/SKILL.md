---
name: davinci-resolve-fusion-spline-handles
title: "Fusion 样条线编辑器的切线与独立手柄"
description: "单独显示动画通道，调整贝塞尔切线，分开控制进入和离开关键帧的速度。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["样条线", "贝塞尔", "平滑", "独立手柄"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1476–1495"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1476"
---

# Fusion 样条线编辑器的切线与独立手柄

样条线编辑器横轴为时间，纵轴为参数值。水平切线表示该关键帧处的瞬时变化率为零。

1. 按 **Shift+5** 到 Fusion 页，按 **Shift+Space** 添加 `Transform`（变换）。点击检查器中大小旁的菱形，移到另一帧更改大小。再设第三个值便有中间关键帧。

2. 打开 `样条线`，只勾选变换的大小曲线，点击缩放至适合。水平拖动关键帧改变时间，垂直拖动改变数值。

3. 选中间关键帧，右键选平滑（Smooth）或按 **Shift+S**。拖动手柄改变斜率，另一端联动以保持切线连续。

![连续切线与独立调整的离开斜率](./assets/diagram.svg)

4. 按住 **Cmd**（Windows **Ctrl**）拖一侧手柄可临时解除联动。右键 → `Options > Independent Handles` 可对整张曲线图启用独立手柄。

5. 选线性（Linear）恢复直线连接。平滑曲线可能在两帧之间越过极值，将手柄拉近关键帧可限制过冲。
