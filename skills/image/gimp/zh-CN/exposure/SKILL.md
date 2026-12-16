---
name: gimp-exposure
title: "曝光档位与黑电平"
description: "按档位调整亮度，保留高精度高光数据。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["曝光", "减一档", "基准", "加一档", "色彩调整"]
sources:
  - title: "GIMP 3.0 — Exposure"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-exposure.html"
  - title: "GIMP 3.0 — “Encoding” Submenu"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-image-encoding.html"
---

# 曝光档位与黑电平

曝光在线性光中按倍数计算。相差一档，光值翻倍或减半。

`颜色 > 曝光`

1. 大幅校正时从浮点图像开始。选图层，同时预览暗部和亮部。
2. 先将黑电平留在零。**+1 EV** 时线性值 0.25 变为 0.5，**−1 EV** 时变为 0.125。
3. 提高黑电平可压下抬起的黑位。观察暗部是否挤到零点。

![减一档 · 基准 · 加一档](./assets/diagram.svg)

4. 降低曝光可显出浮点数据中超过白点的数值。来源已剪切成平坦色块时没有细节可恢复。
5. 可用时关闭合并滤镜。在 fx 列表里把曝光放在后续反差调整的下方。
