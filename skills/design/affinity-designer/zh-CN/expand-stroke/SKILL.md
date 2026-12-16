---
name: affinity-designer-expand-stroke
title: "展开笔画与可编辑边界"
description: "把矢量笔画转换为填充几何，便于编辑边缘与输出 SVG。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["中心线", "展开笔画", "编辑边界", "转换为曲线"]
sources:
  - title: "Affinity Designer 2 · 展开笔画"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/CurvesShapes/expandStroke.html"
  - title: "Affinity Designer 2 · 将对象转换为曲线"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ObjectControl/converttocurves.html"
  - title: "Affinity Designer 2 · 笔画面板"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Panels/strokePanel.html"
---

# 展开笔画与可编辑边界

把矢量笔画转换为填充几何，便于编辑边缘与输出 SVG。

1. 用**移动工具 (V)** 选择带笔画的路径。在**窗口 > 笔画**确定宽度、连接、端头和压力。后续还需调整中心线时保留副本。

2. 选择**图层 > 展开笔画**。笔画的可见边界形成带填充的闭合路径。有填充的形状会将轮廓与原填充分开。

![展开笔画与可编辑边界 · 中心线 · 展开笔画 · 编辑边界](./assets/controls.svg)

3. 用**节点工具 (A)** 单独移动一侧的节点，另一侧保持不动。展开后的厚度由几何形状决定，再调笔画宽度会为所得轮廓添加笔画。

4. 用**图层 > 转换为曲线**可显示实时形状的路径，同时保留可编辑笔画。SVG 输出前要固定边缘时再展开。像素画笔笔迹无法展开为路径。
