---
name: lightroom-classic-point-color
title: "点颜色取样、范围限制与偏移"
description: "点颜色以取样的色相、饱和度和亮度界定选区，再单独调整目标颜色。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["点颜色", "可视化范围", "偏差", "混色器"]
sources:
  - title: "使用颜色混合工具编辑图像"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/color-mixer.html"
  - title: "Lightroom Classic 蒙版工具"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/masking.html"
  - title: "What's New in Lightroom Classic 15.0, Mobile & Desktop (October 2025)? *** includes Classic 15.0.1 bug fixes *** | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/whats-new-in-lightroom-2025-10/"
---

# 点颜色取样、范围限制与偏移

在**修改照片 > 混色器 > 点颜色**用滴管点代表性色块，避开溢出高光或噪点阴影。每次取样生成可重新编辑的色板。

1. 勾选**可视化范围**，未选区域褪色。先收窄**范围**排除相邻杂色，再展开范围旁的箭头。
2. 分别调色相、饱和度和亮度范围。内侧手柄界定充分生效的区间，外侧控制渐变过渡。收窄亮度可避开同色相的亮区。

![取样 · 范围与过渡 · 偏移后](./assets/controls.svg)

3. 关闭预览。**色相偏移**改变色相，**饱和度偏移**改变纯度，**亮度偏移**改变明暗。调低**偏差**让邻近颜色趋同，提高则拉开差异。
4. 另选色板可做独立校正。其他位置有相同颜色时，先按 **Shift+W** 建立空间蒙版，再用蒙版内的**点颜色**。

![取样橙色 · 色相向红偏移](./assets/comparison.png)
