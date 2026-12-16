---
name: sketch-glass-effect
title: "玻璃效果的折射与表面控制"
description: "分别调整玻璃效果的模糊、扭曲、边缘厚度、色散和亮度。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["玻璃", "扭曲", "深度", "色散"]
sources:
  - title: "Glass"
    url: "https://www.sketch.com/docs/components-and-styles/styling/effects/glass/"
  - title: "Layer and Background Blur"
    url: "https://www.sketch.com/docs/components-and-styles/styling/effects/layer-and-background/"
---

# 玻璃效果的折射与表面控制

选前景表面并用 **Inspector → Effects → + → Glass**。背景形状透过玻璃显现，前景细节保持清晰。

- **Auto** 提供 Apple 界面常见的磨砂外观。切到 **Custom** 可分别调整光学参数。

- 在有细节的背景上调 **Blur** 使其柔化。提高 **Distortion** 可让透过表面看到的轮廓弯曲。

![三块玻璃分别示意背景细节、折射和边缘高光](./assets/glass-effect.svg)

- 用 **Depth** 调整模糊边缘呈现的厚度。**Chromatic aberration** 在轮廓旁增加彩色边缘。

- **Brightness** 管表面明暗，**Saturation** 管透过玻璃的色彩浓度。双击相应滑块可重置。

- **Specular highlights** 增加镜面反光。只需要均匀或渐进磨砂时，**Background Blur** 也提供饱和度控制。
