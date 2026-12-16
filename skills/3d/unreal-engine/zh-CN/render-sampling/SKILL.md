---
name: unreal-engine-render-sampling
title: "MRQ空间采样、时间切片与预热"
description: "权衡抗锯齿、运动模糊及首帧所需的模拟历史。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["影视", "MRQ", "Temporal Sample Count", "Engine Warm Up Count"]
sources:
  - title: "Epic Games · 虚幻引擎中的过场动画渲染图像质量设置"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/cinematic-rendering-image-quality-settings-in-unreal-engine?application_version=5.6"
---

# MRQ空间采样、时间切片与预热

**影片渲染队列 → 作业设置 → +设置 → 抗锯齿**

权衡抗锯齿、运动模糊及首帧所需的模拟历史。

- **空间采样数**在同一时刻偏移采样多次，**时间采样数**在快门区间内对多个子帧求值。

- 空间2 × 时间8表示每输出帧累积16次。将动画和摄像机轨道向首帧前延伸，覆盖镜头外的采样。

- 超过TAA默认八个采样位置时，用**覆盖抗锯齿 → 无**让MRQ累积，或把 `r.TemporalAASamples` 提高到采样乘积供TAA使用。

![空间 / 偏移 · 时间 / 快门 · 预热 / 历史](./assets/controls.svg)

- **引擎预热计数**在捕获前推进模拟。开启**渲染预热帧**会向GPU提交这些帧，适用于GPU粒子等效果。

- **渲染预热计数**在同一时刻建立时间历史。**使用镜头切换进行预热**按向前延伸的镜头切换分段确定预卷。
