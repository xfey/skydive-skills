---
name: davinci-resolve-fusion-point-tracker
title: "Fusion 点跟踪器的图案搜索与运动匹配"
description: "设置图案框与搜索框，选择单点或双点跟踪，把运动应用于前景或用于稳定背景。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["跟踪器", "运动匹配", "自适应模式", "稳定"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1724–1729, 1744–1746, 2774–2782"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1724"
---

# Fusion 点跟踪器的图案搜索与运动匹配

一个跟踪点提供位置。同一刚性表面上相距较远的两点还可通过连线角度与距离变化解算旋转和缩放。

1. 按 **Shift+5** 到 Fusion 页，选 MediaIn1，按 **Shift+Space** 添加 `Tracker`（跟踪器）。底片接橙色背景，跟踪器接 MediaOut1，按 **1** 查看。

2. 把内侧图案框放在独特纹理上，外侧搜索框略大于相邻帧最大位移。搜索区过大容易误选相似纹理。

3. 需要第二点时在跟踪器列表点击添加。向前跟踪，回起点再向后跟踪。`Adaptive Mode` 选 None 保留初始图案，Every Frame 逐帧更新，可能累积漂移。

![内层图案框、外层搜索框与双点运动关系](./assets/diagram.svg)

4. 设 `Operation > Match Move`（运动匹配）。只接背景时用 `Merge > BG Only` 稳定底片。仅启用跟踪点能解算的运动分量。

5. 要让前景跟随运动，将叠加图接绿色前景，选 `FG Over BG`。在前景分支插入变换可调整偏移而不改跟踪路径。
