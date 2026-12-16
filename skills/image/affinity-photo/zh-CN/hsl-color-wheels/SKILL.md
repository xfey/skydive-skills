---
name: affinity-photo-hsl-color-wheels
title: "HSL 色轮与 HSV 响应"
description: "独立调节多个色相范围并控制相邻颜色间的衰减。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["HSL", "HSV", "色轮", "主要", "色相拾取器", "外侧手柄"]
sources:
  - title: "Affinity Photo 2 · HSL 调整"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Adjustments/adjustment_HSL.html"
  - title: "Affinity Photo 2 · 键盘快捷方式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# HSL 色轮与 HSV 响应

独立调节多个色相范围并控制相邻颜色间的衰减。

1. 按 **⌘U**（**Ctrl+U**）打开 **HSL**。**主要** 影响全部色相。选中彩色圆点以启用 **色相拾取器**，再采样目标色系的中心颜色。

2. 在 **色轮** 上，内侧节点界定完全生效区，外侧节点控制向邻近色相的过渡。拖动中央弧段旋转整段，拖动侧弧移动一对节点。

![HSL 色轮与 HSV 响应 · 主要 · 色相拾取器 · 外侧手柄](./assets/controls.svg)

3. 为这一色系设置 **色相偏移**、**饱和度偏移** 和 **光度偏移**。切换到另一圆点可在同一个调整中加入独立校正。

4. 开启 **HSV** 后明度取 RGB 最大分量，HSL 的亮度取最大与最小分量的平均值。切换模型后重新平衡饱和度与明暗。
