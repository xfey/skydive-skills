---
name: unreal-engine-sequence-curves
title: "变换打帧、插值与切线手柄"
description: "为指定变换通道打帧并控制帧间加速度。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["影视", "Auto Key", "Curve Editor", "Tangents"]
sources:
  - title: "Epic Games · 在虚幻引擎中创建动画关键帧"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/creating-animation-keyframes-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的动画曲线编辑器"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/animation-curve-editor-in-unreal-engine?application_version=5.6"
---

# 变换打帧、插值与切线手柄

**Sequencer → Actor绑定 → 变换 → 添加关键帧菱形按钮**

为指定变换通道打帧并控制帧间加速度。

- 选中Actor，在Sequencer按 **S** 为变换打帧。**⇧W / ⇧E / ⇧R（Shift+W / E / R）**分别为位置、旋转或缩放打帧。

- 使用**自动打帧**前先设置初始关键帧。按需选择全部、分组或仅更改的通道，控制关联通道打帧范围。

- 右键关键帧 → **插值**。常量保持到下一帧点，线性使用固定斜率，三次插值使用切线。

![关键帧 / 时间 · 线性 / 固定斜率 · 三次插值 / 缓动](./assets/controls.svg)

- 打开**曲线编辑器**，选择通道后按 **F** 聚焦所选帧。横轴是时间，纵轴是数值。斜率越陡变化越快。

- **自动**重算切线，**用户**保持手柄共线，**断开**允许入射与出射斜率不同。放平手柄可缓停。
