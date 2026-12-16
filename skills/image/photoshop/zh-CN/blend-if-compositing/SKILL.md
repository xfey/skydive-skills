---
name: photoshop-blend-if-compositing
title: "混合颜色带的通道阈值与滑块拆分"
description: "用本图层和下一图层两组滑块，按亮度或单通道数值控制图层可见范围。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [混合颜色带, 混合选项, 分离滑块, 纹理合成, 去白底]
sources:
  - title: "使用 Photoshop 中的高级混合选项"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/apply-layer-effects/use-advanced-blending-options.html"
  - title: "Working with Layer Blend If Sliders in Adobe Photoshop - Retouching Academy"
    url: "https://retouchingacademy.com/working-with-layer-blend-if-sliders-in-adobe-photoshop/"
---

# 混合颜色带的通道阈值与滑块拆分

混合颜色带只控制可见性，保留原始像素。**本图层** 判断当前层的数值，**下一图层** 判断下方合成画面的数值。

1. 双击图层名称旁的空白处，或选 `图层 > 图层样式 > 混合选项`。**混合颜色带** 选 **灰色** 时按亮度判断，选 **红、绿、蓝** 之一时按对应通道判断。
2. 在 **本图层** 将黑色滑块右移可隐藏暗部，将白色滑块左移可隐藏高光。刻度范围为 **0–255**。
3. 按住 **Option**（Windows **Alt**）拖动滑块的一半将其拆开。白色滑块拆到 **190 / 240** 时，当前层从 190 到 240 逐渐淡出，更亮的像素完全隐藏。

![本图层在 190 至 240 之间逐渐淡出](./assets/paper.svg)

4. 在 **下一图层** 将黑色滑块拆到 **20 / 65**，白色滑块拆到 **185 / 235**。下方合成画面中低于 20 或高于 235 的区域会完全透出。
5. 在 **65 到 185** 之间，第二组滑块不改变当前层的可见性。出现硬边时，拉大对应两半的间距。把两半拖回重合位置即可合拢。

![下一图层的暗部过渡为 20 到 65，高光过渡为 185 到 235](./assets/surface.svg)
