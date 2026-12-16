---
name: affinity-photo-live-range-masks
title: "色调、光度与频率实时蒙版"
description: "用随图像变化而更新的蒙版分离色相区间、明暗范围或特定尺度的细节。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["实时蒙版", "频率", "色调范围蒙版", "光度范围蒙版", "带通蒙版"]
sources:
  - title: "Affinity Photo 2 · 实时图层蒙版"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/LiveMasks/liveLayerMasks.html"
  - title: "Affinity Photo 2 · 实时色调范围蒙版"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/LiveMasks/mask_liveHueRange.html"
  - title: "Affinity Photo 2 · 实时光度范围蒙版"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/LiveMasks/mask_liveLuminosityRange.html"
  - title: "Affinity Photo 2 · 实时带通蒙版"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/LiveMasks/mask_liveBandPass.html"
---

# 色调、光度与频率实时蒙版

用随图像变化而更新的蒙版分离色相区间、明暗范围或特定尺度的细节。

1. 打开 **图层 > 新建实时蒙版图层**。在 **色调范围蒙版** 中用 **色相拾取器** 取样。拖动中央弧段可同时旋转四个节点，拖动侧弧可移动一对过渡节点。

2. **光度范围蒙版** 的横轴从阴影到高亮。压低两端、保持中央较高即可显示中间色调。取消 **线性** 可使过渡平滑。

![色调、光度与频率实时蒙版 · 色调范围蒙版 · 光度范围蒙版 · 带通蒙版](./assets/controls.svg)

3. 在 **带通蒙版** 中用 **低频段** 和 **高频段** 限定细节频率。压低 **强度贴图图形** 的局部，可抑制相应明暗范围内的响应。

4. **反转输出** 交换隐藏和显示区域。**模糊半径** 柔化所得边界。双击实时蒙版缩略图可重新编辑。**合并** 会将其与下方图层合为一体。
