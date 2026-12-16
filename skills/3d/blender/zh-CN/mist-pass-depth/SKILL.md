---
name: blender-mist-pass-depth
title: "雾场通道的起点、深度衰减与合成"
description: "将摄像机距离映射为有限范围的遮罩，用渲染通道混合远景颜色。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["雾场通道", "深度", "渲染层", "合成器"]
sources:
  - title: "Blender 4.5 · 通道"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/layers/passes.html"
  - title: "Blender 4.5 · 世界环境"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/lights/world.html"
  - title: "Blender 4.5 · 混合颜色节点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/compositing/types/color/mix/mix_color.html"
---

# 雾场通道的起点、深度衰减与合成

雾场提供经过过滤的 0…1 距离遮罩，Z 通道提供深度值。需要光线实际散射时使用体积散射。

- 在 **视图层属性 → 通道 → 数据** 打开 **雾场**，到 **世界属性 → 雾场通道** 设置范围。

- **起始** 是近端距离，**深度** 是跨度。起始 5 m、深度 20 m 时，远端在 **25 m**。

- **线性** 衰减的遮罩为 `clamp((距离 − 起始) / 深度, 0, 1)`，15 m 处为 0.5。**二次型** 将主要变化推向远端。

![起始 5 米、深度 20 米的线性范围](./assets/controls.svg)

- 按 **F12** 渲染。合成器按 **Shift+A** 搜 **混合颜色**，将 **渲染层 → 雾场** 接系数，图像接第一路颜色，第二路设远景色。

- 单独接雾场到 **预览器** 可观察截断范围。混合结果在 4.5 接 **合成**，5.0 接 **组输出** 的第一个图像输入。
