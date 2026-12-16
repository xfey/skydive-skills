---
name: lightroom-classic-range-masks
title: "颜色范围、明亮度范围与深度范围蒙版"
description: "范围蒙版按颜色、明亮度或距离筛选像素，可与空间选区相交。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["范围蒙版", "颜色范围", "明亮度范围", "深度范围"]
sources:
  - title: "Lightroom Classic 蒙版工具"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/masking.html"
  - title: "What's new in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/introduction-to-lightroom-classic/whats-new.html"
  - title: "How do I change a color using a Color Range selection? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/change-color-using-color-range/"
---

# 颜色范围、明亮度范围与深度范围蒙版

按 **Shift+W** 选**创建新蒙版 > 范围**。要限定区域，先选现有蒙版，再从**… > 使用以下方式与蒙版相交**选范围工具。

1. **颜色范围**可点取或拖框采样。按 **Shift** 点选最多五个样本，按 **Option**（Windows **Alt**）点选移除。调**优化**控制容差。
2. **明亮度范围**可拖框采样或手动定端点。0–100 中 0 是黑色。内侧界限圈定目标色调，外侧手柄拉开可柔化过渡。

![渐入 · 完全选中 · 渐出](./assets/controls.svg)

3. 打开**显示明亮度蒙版**，灰度底上的红色表示入选区域。收窄亮端可避开镜面高光。
4. **深度范围**按距离取段。16.0 可生成深度图或使用内嵌深度。点取目标平面，移动两端，再用画笔减去深度误判区。

![原始色调 · 明亮度选区](./assets/comparison.png)
