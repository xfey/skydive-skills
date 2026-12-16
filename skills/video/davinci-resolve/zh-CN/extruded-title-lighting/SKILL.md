---
name: davinci-resolve-extruded-title-lighting
title: "制作带挤出厚度与灯光的三维标题"
description: "用 Text 3D、摄像机与平行光创建立体文字，渲染为二维图像后叠加到实拍画面。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [Fusion, 三维文字, 灯光, 渲染器3D]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 视觉特效指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Fusion-Visual-Effects.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 85 · 3D Compositing Basics"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# 制作带挤出厚度与灯光的三维标题

让产品标题缓慢转正，露出倒角高光。三维检视器可见灯光时，最终渲染器仍可能没有启用灯光。

1. 在 `Fusion` 点节点区空白处，按 **Shift+Space** 添加 `Text 3D`（三维文字）。输入短标题，在 `Extrusion`（挤出）中试用深度 **0.08**、倒角深度 **0.01**。接入 `Merge 3D`（合并3D）。
2. 将 `Camera 3D`（摄像机）和 `Directional Light`（平行光）分别接入同一个合并3D。摄像机移至 **Z = 3**，朝向原点。灯光绕 Y 轴转约 **30°** 照亮侧面。

![俯视图中的摄像机、平行光和挤出文字](./assets/rig.svg)

3. 将合并3D 接入 `Renderer 3D`（渲染器3D），选择场景摄像机，勾选 `Enable Lighting`（启用灯光）。选渲染器按 **2**，调摄像机 Z 使标题完整入画。
4. 渲染器接二维 `Merge`（合并）的绿口，`MediaIn1` 接黄口，输出到 `MediaOut1`。侧面全黑时在合并3D 上再接一盏低强度 `Ambient Light`（环境光）。
5. 在三维文字的 `Transform`（变换）选项卡为 Y 轴旋转打关键帧，第 0 帧 **−25°**、第 24 帧 **0°**。看渲染结果微调倒角高光。

![渲染器3D 将场景变成 RGBA 图像后再二维合并](./assets/render.svg)
