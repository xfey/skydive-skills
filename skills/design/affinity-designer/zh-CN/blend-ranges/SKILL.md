---
name: affinity-designer-blend-ranges
title: "按色调范围混合图层"
description: "淡化纹理中的指定色调，或透出下方图层的高光。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["源图层阴影", "下层高光", "柔和过渡", "混合选项"]
sources:
  - title: "Affinity Designer 2 · 图层混合范围"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Layers/layerBlendRanges.html"
  - title: "Affinity Designer 2 · 快速效果面板"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Panels/layerFxPanel.html"
---

# 按色调范围混合图层

淡化纹理中的指定色调，或透出下方图层的高光。

1. 选中纹理图层，单击**图层**面板的**混合选项**。选择合成通道或单个颜色通道。图表从左侧暗部过渡到右侧亮部。

2. 在**源图层范围**中下拉左侧节点以淡化源图层的暗像素。在右侧稍远处添加满高度节点，保留中间调和亮部。

![按色调范围混合图层 · 源图层阴影 · 下层高光 · 柔和过渡](./assets/controls.svg)

3. 在**基本成分范围**中下拉右侧节点，让纹理下方的高光透出。此时控制显隐的色调取自下方合成结果。

4. 单击线条插入节点，用**输入**指定色调值，用**输出**控制该处的不透明度。取消**线性**可平滑插值。选中新增点并按 **Delete**（**Backspace**）简化过渡。
