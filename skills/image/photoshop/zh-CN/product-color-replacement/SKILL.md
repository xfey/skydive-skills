---
name: photoshop-product-color-replacement
title: "色相/饱和度的色段、蒙版与中性色换色"
description: "限定色相区间与过渡范围，按原有饱和度和明度选择换色方法。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [色相/饱和度, 换色, 纯色, 产品摄影]
sources:
  - title: "在 Photoshop 中使用色相或饱和度替换对象颜色 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/selective-color-adjustments/replace-object-colors-by-applying-a-hue-or-saturation-adjustment.html"
  - title: "在 Photoshop 中调整色相和饱和度 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/color-corrections/apply-a-hue-or-saturation-adjustment.html"
  - title: "How to Change the Color of Anything in Photoshop, Even Difficult Images - PhotoshopCAFE"
    url: "https://photoshopcafe.com/change-color-any-object-photoshop/"
---

# 色相/饱和度的色段、蒙版与中性色换色

图层蒙版限定位置，色相区间限定蒙版内参与调整的颜色。中性像素缺少可供偏移的色相信息。

1. 需要限定位置时先用 **对象选择工具（W）** 建选区，再选 `图层 > 新建调整图层 > 色相/饱和度`，选区自动成为蒙版。
2. 在 **属性** 中指定色段。临时大幅移动 **色相** 观察范围。内侧手柄限定完全生效的区间，外侧手柄控制过渡宽度。

![换色范围，原色，图层蒙版，色相偏移](./assets/diagram.svg)

3. 先让 **明度** 保持 **0**，调 **色相** 与 **饱和度**。选 **颜色** 模式可保留明度。勾选 **着色** 可赋予统一色相，灰色中间调也能着色。
4. 白色区域可用同一选区建立 `图层 > 新建填充图层 > 纯色`。**正片叠底** 让白色变成填充色，同时保留明暗层次。用蒙版排除镜面高光。

![换色方式，有色区域，白色区域，保护区域](./assets/settings.svg)

![面料换色插画前后对比](./assets/before-after.png)
