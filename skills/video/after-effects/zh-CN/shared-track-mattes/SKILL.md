---
name: after-effects-shared-track-mattes
title: "轨道遮罩：来源复用、Alpha 与亮度模式"
description: "将同一来源分配给多个图层，逐层设置反转并控制软边叠加的不透明度。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: [轨道遮罩, Alpha 遮罩, 亮度遮罩, 反转, 转场]
sources:
  - title: "轨道遮罩和移动遮罩"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-transparency-and-compositing/work-with-track-mattes-and-traveling-mattes/track-mattes-and-traveling-mattes.html"
  - title: "School of Motion • How To Use Track Mattes in After Effects"
    url: "https://schoolofmotion.com/blog/how-to-use-track-mattes-in-after-effects"
---

# 轨道遮罩：来源复用、Alpha 与亮度模式

轨道遮罩读取另一图层的透明度或亮度。每个接收层可单独选择来源通道和反转状态。

1. 在时间轴按 **F4** 显示 **模式**，也可按住 **Control** 单击列标题（Windows **右击**），选 `列 > 模式`。遮罩源可以位于同一合成内的任意层级。

2. 在接收层的 **轨道遮罩** 列选来源，或将遮罩关联器拖到源图层。仅用作遮罩时，关闭源图层的视频开关。

3. 选 **Alpha 遮罩** 读取透明度，选 **亮度遮罩** 读取明暗。不透明黑色在 Alpha 模式下完全通过，在亮度模式下完全遮挡。不透明白色在两种模式下都通过。

![隐藏的遮罩源同时驱动正常和反转 Alpha 遮罩](./assets/routing.svg)

4. 在另一接收层指定同一来源，打开 **反转** 得到互补结果。为源图层的 **位置（P）** 或 **缩放（S）** 设置动画，各层的遮罩边界会同步移动。

![Alpha 与亮度模式对不透明黑、灰、白的响应](./assets/channels.svg)

5. 在 **正常** 混合模式下，两个互补的 50% 透明度图层叠加后总不透明度为 **75%**。要让软边合成保持不透明，底层完整显示，仅给上层指定遮罩。
