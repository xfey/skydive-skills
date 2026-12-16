---
name: sketch-scale-outlines
title: "等比缩放、改尺寸与描边转轮廓"
description: "让描边、圆角和阴影随几何尺寸等比变化，或把描边转成可编辑的填充路径。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["缩放", "描边轮廓", "转轮廓", "圆角", "调整尺寸"]
sources:
  - title: "Scaling layers"
    url: "https://www.sketch.com/docs/designing/layer-basics/scaling-layers/"
  - title: "Vector editing"
    url: "https://www.sketch.com/docs/designing/vector-editing/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# 等比缩放、改尺寸与描边转轮廓

当前版 **Layer → Transform → Scale** 用 **K**。旧教程中的 ⌘K 现在默认打开 Command Bar。

- 在检查器直接改宽高属于普通尺寸调整。即使锁定宽高比，描边粗细、圆角半径与阴影尺寸通常也保持原值。

- 在 **Inspector → Layout · Scale** 选角、边或中心作固定基点，改变比例即可在画布预览。

![宽度翻倍时普通调整仍为 2 点描边，Scale 将其放大到 4 点](./assets/scale-outlines.svg)

- 缩放至 200% 后，2 点描边变 4，半径 8 变 16，阴影模糊 6 变 12。以某一边为基点可保持该边对齐。

- 缩放时按 **⌃** 跳过吸附，点 **Done** 或按 **Return** 完成。

- 要做描边转轮廓，先退出锚点编辑，选带描边的形状，用 **Layer → Convert to Outlines**（⌥⌘O）。描边变成可编辑的填充形状。默认设置下 **⇧⌘O** 用于打开本地文档。
