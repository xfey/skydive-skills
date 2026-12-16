---
name: affinity-photo-blur-denoise
title: "高斯模糊、双向模糊与去噪"
description: "权衡采样半径、色调容差以及独立的照度和颜色降噪。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["去噪", "实时滤镜", "输入", "高斯模糊", "双向模糊"]
sources:
  - title: "Affinity Photo 2 · 高斯模糊"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Filters/filter_gaussianBlur.html"
  - title: "Affinity Photo 2 · 双向模糊"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Filters/filter_bilateralBlur.html"
  - title: "Affinity Photo 2 · 去噪"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Filters/filter_denoise.html"
---

# 高斯模糊、双向模糊与去噪

权衡采样半径、色调容差以及独立的照度和颜色降噪。

1. 在图层面板选 **实时滤镜 > 高斯模糊**。**半径** 控制平均化的空间尺度，半径越大，像素值跨纹理和边缘扩散得越远。

2. 用 **双向模糊** 时，**半径** 决定邻域大小。较低的 **容差** 可排除色调差异大的像素，提高容差会平滑更大的差异，也会削弱边缘分隔。

![高斯模糊、双向模糊与去噪 · 输入 · 高斯模糊 · 双向模糊](./assets/controls.svg)

3. 在 **去噪** 中用 **颜色** 处理彩斑，**照度** 处理明暗颗粒。提高 **照度细节** 可保留细小边界，降低则能抑制更多纹理。

4. 在 100% 缩放下分别调节 **照度贡献** 与 **颜色贡献**，独立混入两种处理结果。把滤镜嵌套到单层，避免影响上方新增的细节。
