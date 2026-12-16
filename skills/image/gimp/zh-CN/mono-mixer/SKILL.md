---
name: gimp-mono-mixer
title: "单色混合器的灰度权重"
description: "通过 RGB 自定义比例在黑白结果中分离相近亮度的颜色。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["单色混合器", "灰度", "去色", "RGB", "色彩调整"]
sources:
  - title: "GIMP 3.0 — Mono Mixer"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-mono-mixer.html"
  - title: "GIMP 3.0 — Desaturate"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-desaturate.html"
---

# 单色混合器的灰度权重

此滤镜在 RGB 文档内生成中性色，其他图层仍能保留彩色。

`颜色 > 分量 > 单色混合器`

1. 分别用 **1,0,0**、**0,1,0**、**0,0,1** 对比通道，找出能拉开关键色调的一组。
2. 红绿蓝可从 **0.3, 0.6, 0.1** 开始。未经归一化时总和为 1 可保留等值灰。
3. 提高一路同时降低另一路可改变相对亮度。蓝色权重太高可能突出噪点。

![颜色输入 · 通道权重 · 单色结果](./assets/diagram.svg)

4. 权重总和偏大时启用亮度保持来归一化。使用负权重后检查高光端。
5. 固定算法可比较`颜色 > 去色 > 去色`。文件必须单通道时再另转灰度模式。
