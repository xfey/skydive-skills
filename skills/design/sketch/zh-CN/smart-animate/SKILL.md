---
name: sketch-smart-animate
title: "智能动画与图层显隐"
description: "跨框架匹配图层，定位溶解过渡原因，并触发局部显隐变化。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["智能动画", "溶解", "滑动", "可见性", "悬停"]
sources:
  - title: "Adding animations"
    url: "https://www.sketch.com/docs/prototyping/animating/"
  - title: "Customizing layer visibility"
    url: "https://www.sketch.com/docs/prototyping/customizing-layer-visibility/"
  - title: "Previewing prototypes"
    url: "https://www.sketch.com/docs/prototyping/previewing-prototypes/"
---

# 智能动画与图层显隐

选两框架间的交互，打开 **Inspector → Prototype → Navigate → Animation** 选择过渡。

- **Instant** 直接跳转，**Dissolve** 交叉淡化，**Slide** 从 **Direction** 指定方向滑入。带时间的过渡可调时长和缓动。

- 用 **Smart Animate** 时将对应层放在两框架内，名称与类型保持一致。在目标框架修改位置、大小或旋转。

![同名同类型图层可过渡几何变化，异名图层缺少配对](./assets/smart-animate.svg)

- 颜色、混合与滤镜变化会在几何过渡的同时溶解。锚点数量不同的形状、描边、文字、渐变和浮层无法直接做这类插值。

- 要在原位变更状态，选图层打开 **Prototype → Visibility → +**，将 **Action** 设为 **Show**、**Hide** 或 **Toggle**。

- **Hover** 响应指针移入，**Press** 响应鼠标或触屏按压。用 **⌘P** 预览，连续按压可观察 Toggle 的往复变化。
