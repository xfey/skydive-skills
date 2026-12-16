---
name: unreal-engine-optimization-views
title: "解读优化视图模式"
description: "区分光源重叠、像素着色开销与三角形覆盖效率。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["世界", "Shader Complexity", "Quad Overdraw", "Light Complexity"]
sources:
  - title: "Epic Games · 虚幻引擎视图模式"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/viewport-modes-in-unreal-engine?application_version=5.6"
---

# 解读优化视图模式

**视口 → 有光照 → 优化视图模式**

区分光源重叠、像素着色开销与三角形覆盖效率。

- 选择**光线复杂度**，按 ⌥7（Alt+7）查看影响表面的非静态光源数量。在图例高值区域缩小重叠的衰减半径。

- **着色器复杂度**快捷键为 ⌥8（Alt+8），根据指令和重复绘制估算像素开销。多层透明表面可使红色趋向白色。

- 纹理读取延迟和循环成本各异。相同的指令数可能产生不同的GPU耗时。

![光源重叠 / 数量 · 着色开销 / 层数 · 2 × 2 / 空闲通道](./assets/controls.svg)

- **四边形过度绘制（Quad Overdraw）**突出显示覆盖不完整的2×2像素组。细长三角形和远处密集网格即便着色简单也会浪费计算。

- 在固定视距下比较**着色器复杂度与四边形**。回到有光照模式，用 `ProfileGPU` 测量相关渲染通道。
