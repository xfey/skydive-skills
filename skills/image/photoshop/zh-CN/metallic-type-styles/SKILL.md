---
name: photoshop-metallic-type-styles
title: "金属字图层样式的渐变叠加与斜面和浮雕"
description: "用色标间距控制反光带宽度，独立调整斜面深度和图层效果比例。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [图层样式, 金属字, 斜面和浮雕, 渐变叠加]
sources:
  - title: "Photoshop 中的图层样式效果和选项 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/apply-layer-effects/layer-style-effects-and-options-overview.html"
  - title: "在 Photoshop 中缩放图层效果 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/apply-layer-effects/scale-layer-effects.html"
  - title: "金属字，用ps制作黄金质感的金属文字 - 金属字 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2018/146436.html"
---

# 金属字图层样式的渐变叠加与斜面和浮雕

按最细笔画确定斜面大小，两侧斜面之间留出平面显示反光带。

1. 保留 **文字工具（T）** 创建的文字层。选 `图层 > 图层样式 > 渐变叠加`，设 **线性、90°、缩放 100%**。
2. 单击渐变条，在 **0、45、53、100%** 依次放 **#75421A、#FFE69B、#98581B、#FFF3C2**。中间两个色标靠近，形成硬反光。

![金属反光，线性渐变，紧邻色标，斜面边光](./assets/diagram.svg)

3. 启用 **斜面和浮雕 > 内斜面**。**深度** 控制起伏强度，**大小** 控制宽度，**软化** 控制边缘过渡。40 px 笔画可分别从 **160%、7 px、1 px** 试起。
4. 关闭 **使用全局光** 可独立设定光向。高光试 **滤色**，阴影试 **正片叠底**。缩放文字后用 `图层 > 图层样式 > 缩放效果` 按相同比例调整样式。

![图层样式，渐变叠加，内斜面，软化](./assets/settings.svg)
