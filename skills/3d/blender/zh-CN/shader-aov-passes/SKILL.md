---
name: blender-shader-aov-passes
title: "着色器 AOV 的名称、数据类型与自定义通道"
description: "将着色器中间颜色或标量遮罩输出为合成器可读取的命名通道。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["着色器 AOV", "AOV 输出", "渲染层", "通道"]
sources:
  - title: "Blender 4.5 · AOV 输出节点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/output/aov.html"
  - title: "Blender 4.5 · 通道"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/layers/passes.html"
  - title: "Blender 4.5 · 渲染层节点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/compositing/types/input/scene/render_layers.html"
---

# 着色器 AOV 的名称、数据类型与自定义通道

AOV 在渲染时记录着色器值，可输出同一材质内部变化的程序化遮罩。

- 在 **视图层属性 → 通道 → 着色器 AOV** 点 **+**，输入 `mask_a` 等唯一名称，避开内置通道名与重复名称。

- 单个标量选 **值**，RGB 数据选 **颜色**。灰度系数通常只需单通道。

- 着色器编辑器按 **Shift+A** 添加 **AOV 输出**，输入完全相同的通道名，把源值接对应插口。保留原有 **材质输出** 连线。

![三个编辑器共用一个名称](./assets/controls.svg)

- 跨材质汇总时，在各相关着色器中使用同一 AOV 名。通道定义属于视图层，其他需要该通道的层也要添加。

- 按 **F12** 渲染。合成器的 **渲染层** 指定相应视图层，将命名输出接 **预览器** 或系数，用 **文件输出** 单独保存 EXR。
