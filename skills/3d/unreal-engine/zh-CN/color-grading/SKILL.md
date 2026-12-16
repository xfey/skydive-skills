---
name: unreal-engine-color-grading
title: "颜色分级色轮与胶片色调曲线"
description: "分别控制白平衡、分区调色与输出高光压缩。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照", "Color Grading", "Film", "Tone Curve Amount"]
sources:
  - title: "Epic Games · 虚幻引擎颜色分级和胶片色调映射器"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/color-grading-and-the-filmic-tonemapper-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的后期处理效果"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/post-process-effects-in-unreal-engine?application_version=5.6"
---

# 颜色分级色轮与胶片色调曲线

**后期处理体积 → 细节 → 颜色分级**

分别控制白平衡、分区调色与输出高光压缩。

- 分级前固定曝光基准。调整**色温**与**色调**校正中性色。

- **全局**饱和度控制色彩浓度，对比度控制明暗分离。伽马弯曲中间调，增益相乘，偏移相加。

- 在**阴影**、**中间调**或**高光**下分区调整色轮。阴影最大值与高光最小值设置过渡边界。

![色轮 / 平衡 · 趾部与肩部 / 胶片 · 数量 / 作用强度](./assets/controls.svg)

- 在**胶片**中用斜率调总体对比度，趾部调暗部过渡，肩部调亮部过渡。多个镜头可共用胶片设置保持一致。

- 在**杂项**把**色调曲线数量**与**扩充色域**均设0可关闭这两项。交付用OCIO变换仍需在渲染中明确配置。
