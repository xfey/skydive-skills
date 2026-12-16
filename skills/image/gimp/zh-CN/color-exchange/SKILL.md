---
name: gimp-color-exchange
title: "颜色交换与 RGB 容差"
description: "替换采样颜色，分别控制各通道允许的偏差。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["颜色交换", "来源色", "RGB 容差", "目标色", "色彩调整"]
sources:
  - title: "GIMP 3.0 — Color Exchange"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-color-exchange.html"
  - title: "GIMP 3.0 — The “Map” Submenu"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-colors-map-menu.html"
---

# 颜色交换与 RGB 容差

三个阈值在源 RGB 数值周围界定匹配范围。

`颜色 > 映射 > 颜色交换`

1. 用来源滴管点有代表性的内部像素，扩大范围前先选目标色块。
2. 先用窄阈值观察精确匹配，同时查看平坦内部与抗锯齿边界。
3. 漏选像素主要在红色上有差异时，只提高红色阈值。按需再调绿或蓝。

![来源色 · RGB 容差 · 目标色](./assets/diagram.svg)

4. 邻近颜色也发生改变时缩小对应阈值。用选区排除其他位置的同色。
5. 在目标背景上检查边缘像素。整个色相范围内还有变化时可用旋转颜色。
