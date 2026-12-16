---
name: unity-animation-curves
title: "动画曲线、断开切线与过冲"
description: "从斜率读取速度，分别控制关键帧的入射与离开速率。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动画", "Animation", "Curves", "Clamped Auto", "Tangents"]
sources:
  - title: "Unity 6 · 使用动画曲线"
    url: "https://docs.unity3d.com/cn/current/Manual/animeditor-AnimationCurves.html"
  - title: "Unity 6 · 曲线模式中的关键点操作"
    url: "https://docs.unity3d.com/cn/current/Manual/animeditor-KeyManipulationInCurvesMode.html"
---

# 动画曲线、断开切线与过冲

**Window → Animation → Animation → Curves**

从斜率读取速度，分别控制关键帧的入射与离开速率。

- 选择可编辑剪辑与属性通道，选键后在曲线视图按 **F** 聚焦。

- 横轴为时间，纵轴为数值。水平切线的瞬时变化率为零，线段越陡变化越快。

- 右键关键帧选 **Clamped Auto**，平滑相邻段并限制极值附近过冲。

![Linear 匀速 · Clamped Auto 缓入缓出 · Constant 保持后跳变](./assets/controls.svg)

- **Free Smooth** 拖动时两侧控制柄共线。**Broken** 允许入射与出射斜率不同，适合突然反向。

- 两键相对的切线都设 **Linear** 可保持段内匀速。出侧选 **Constant** 会保持当前值直到下一键。

- 给切线开启 **Weighted** 后，控制柄长度和角度共同决定影响。在键附近拖动播放头检查意外峰值。
