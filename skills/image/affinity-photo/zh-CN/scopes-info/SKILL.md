---
name: affinity-photo-scopes-info
title: "范围图表、直方图与固定采样器"
description: "比较各位置的明暗、通道平衡、色相分布与固定点的数值。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["范围", "直方图", "信息", "强度波形", "RGB 示波器", "矢量示波器"]
sources:
  - title: "Affinity Photo 2 · 范围面板"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Panels/scopePanel.html"
  - title: "Affinity Photo 2 · 信息面板"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Panels/infoPanel.html"
  - title: "Affinity Photo 2 · 直方图面板"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Panels/histogramPanel.html"
---

# 范围图表、直方图与固定采样器

比较各位置的明暗、通道平衡、色相分布与固定点的数值。

1. 在 Photo 角色中打开 **窗口 > 范围**。**强度波形** 保留水平位置，纵向表示亮度。**直方图** 按数值统计像素量，不保留位置。

2. **RGB 波形** 叠加各分量，**RGB 示波器** 将它们并排分开。比较同一中性区域的相对高度可定位通道偏差。

![范围图表、直方图与固定采样器 · 强度波形 · RGB 示波器 · 矢量示波器](./assets/controls.svg)

3. 在 **矢量示波器** 上，方向表示色相，离中心越远饱和度越高。**增益** 只提高图表轨迹的亮度。

4. 在 **窗口 > 信息** 中，将目标图标拖到图像上固定读数。用面板菜单的 **添加新采样器** 设置第二个位置。从同一行重新拖出目标可改换位置。分别设置采样器的颜色模型可比较 RGB 与总墨水量。
