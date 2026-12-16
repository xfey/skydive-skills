---
name: unity-rendering-debugger
title: "URP 渲染调试器视图与游戏统计"
description: "单独检查过度绘制、材质通道和光照贡献，同时查看帧计数器。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["分析与构建", "Rendering Debugger", "Stats", "Overdraw", "Material Override"]
sources:
  - title: "Unity 6 · URP 的渲染调试器窗口参考"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/features/rendering-debugger-reference.html"
  - title: "Unity 6 · 渲染统计信息窗口参考"
    url: "https://docs.unity3d.com/cn/current/Manual/RenderingStatistics.html"
---

# URP 渲染调试器视图与游戏统计

**Game view → Stats**

单独检查过度绘制、材质通道和光照贡献，同时查看帧计数器。

- 固定分辨率后打开统计面板，读取 Batches、SetPass calls、Tris 与 Verts，快速了解当前视图绘制量。

- 在相同机位和分辨率下比较。编辑器帧率受调度影响，目标时长应以播放器采集为准。

- 在 URP 打开 **Window → Analysis → Rendering Debugger**。播放模式下 **Display Stats** 提供运行时计数。

![Stats 帧统计 · Overdraw 重复像素 · Material 通道视图](./assets/controls.svg)

- 用 **Rendering → Overdraw** 标记重复绘制区域，通过可用过滤项比较透明与不透明部分。

- 在 **Material → Material Override** 选择 Albedo 或 Normal 分离表面输入。**Material Validation** 标记超出设定范围的数值。

- 用 **Lighting** 调试选项分离光照分量。比较最终图像或帧开销前将调试模式恢复到 **None**。
