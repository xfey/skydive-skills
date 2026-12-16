---
name: after-effects-route-stroke-styling
title: "形状描边：虚线周期、偏移循环与椎体化"
description: "计算虚线无缝循环的偏移量，在同一路径上独立调节描边宽度变化。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["虚线", "椎体化", "偏移", "描边宽度"]
sources:
  - title: "形状图层的绘画和路径操作、形状属性"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/drawing-painting-and-paths/shapes-and-shape-attributes/shape-attributes-paint-operations-path.html"
  - title: "将形状描边椎体化的方法"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/drawing-painting-and-paths/taper-shape-strokes/taper-shape-strokes.html"
---

# 形状描边：虚线周期、偏移循环与椎体化

虚线周期等于图案中各段虚线长度与间隙之和。椎体化独立控制沿路径变化的描边宽度。

1. 在形状图层展开 **内容**，选择路径组，按需选 **添加 > 描边**。开放路径可关闭 **填充**。

2. 展开 `内容 > 形状 1 > 描边 1 > 虚线`，点 **+** 直到出现 **虚线** 和 **间隙**，分别设为 **18** 和 **12**。把 **线段端点** 改为 **圆头端点**。

![一个周期 = 18 + 12、偏移 0、偏移 15、偏移 30](./assets/diagram.svg)

3. 给 **偏移** 做 12 帧的线性动画，从 **0** 到 **30**。按住 **Option**（Windows **Alt**）单击秒表，输入 `loopOut("cycle")`。改成 −30 可反向。

4. 若要单独控制实线宽度，在同组再选 **添加 > 描边**，放在虚线下方。增大实线的 **描边宽度**，让两条描边都能看到。

5. 展开底线的 **椎体化**，长度单位选百分比，设 **起始长度 40%、起始宽度 0%**。长度为零时，即使宽度为零也看不到尖尾。
