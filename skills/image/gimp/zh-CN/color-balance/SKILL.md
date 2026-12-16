---
name: gimp-color-balance
title: "色彩平衡与色温校正"
description: "分开处理全局光源偏移与不同亮度范围内的偏色。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["色彩平衡", "色温", "保持明度", "色偏", "色彩调整"]
sources:
  - title: "GIMP 3.0 — Color Balance"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-color-balance.html"
  - title: "GIMP 3.0 — Color Temperature"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-color-temperature.html"
---

# 色彩平衡与色温校正

色温关联两个白点，色彩平衡在相互重叠的色调范围内调节互补色。

`颜色 > 色彩平衡`

1. 全局偏色可先比较`颜色 > 色温`。以开尔文设原始和目标色温，观察中性区。
2. 在色彩平衡里选阴影、中间调或高光，从偏色最强的范围开始。
3. 滑块向青色移动可减红，向品红减绿，向黄色减蓝。

![偏暖 · 互补色对 · 偏冷](./assets/diagram.svg)

4. 切换**保持明度**比较明暗变化。小幅修正并回看相邻范围。
5. 只重置当前范围以判断它的贡献。用采样点比较不同亮度的中性色。
