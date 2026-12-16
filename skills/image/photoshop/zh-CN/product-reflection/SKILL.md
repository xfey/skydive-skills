---
name: photoshop-product-reflection
title: "垂直翻转与渐变蒙版制作镜面倒影"
description: "沿接触边对齐翻转副本，独立控制倒影的衰减距离、不透明度和模糊量。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [倒影, 产品摄影, 垂直翻转, 渐变蒙版]
sources:
  - title: "Photoshop 中的变换选项 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/crop-resize-transform/transform-manipulate-reshape/transformation-options-in-adobe-photoshop.html"
  - title: "在 Photoshop 中添加和编辑图层蒙版 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-masks/layer-masks/add-layer-masks.html"
  - title: "How to make Reflections in Photoshop - PhotoshopCAFE"
    url: "https://photoshopcafe.com/make-reflections-photoshop/"
---

# 垂直翻转与渐变蒙版制作镜面倒影

平直接触线只需一个反射平面。底边有折角时分离各面，分别对齐各自的接触边。

1. 把抠好的图层转为智能对象，按 **Cmd+J**（Windows **Ctrl+J**）复制。把副本拖到原图下方，选 `编辑 > 变换 > 垂直翻转`。
2. 用 **移动工具（V）** 按住 **Shift** 垂直下移，让两条底边相接。放大到 **100%**，用方向键消除缝隙。
3. 给倒影加白蒙版。用 **渐变工具（G）** 的 **经典渐变** 模式，从接触线向外拉白到黑的线性渐变。拖动长度决定衰减距离。

![接触线，产品，垂直翻转，渐隐倒影](./assets/diagram.svg)

4. 选图像缩略图。2000 px 图用 `滤镜 > 模糊 > 高斯模糊`，设 **1–2 px**。把 **不透明度** 降到 **25–40%**。
5. 斜拍包装时，分别给各面倒影加蒙版，用 `编辑 > 变换 > 扭曲` 对准各自底边的两个端点。

![倒影蒙版，接触处，渐变中点，渐变末端](./assets/settings.svg)

![产品倒影插画前后对比](./assets/before-after.png)
