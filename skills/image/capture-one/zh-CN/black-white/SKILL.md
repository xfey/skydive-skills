---
name: capture-one-black-white
title: "黑白通道混合与分离色调"
description: "原图色相决定黑白混合滑块影响的区域，分离色调则按转换后的明暗着色。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["黑白", "颜色灵敏度", "分离色调", "Black & White", "Color Sensitivity", "Split Tones"]
sources:
  - title: "Black & White tool overview"
    url: "https://support.captureone.com/hc/en-us/articles/360002596237-Black-White-tool-overview"
  - title: "Adjusting black and white tones in a color image file"
    url: "https://support.captureone.com/hc/en-us/articles/360002596277-Adjusting-black-and-white-tones-in-a-color-image-file"
  - title: "Creating a split tone image"
    url: "https://support.captureone.com/hc/en-us/articles/360002596297-Creating-a-split-tone-image"
---

# 黑白通道混合与分离色调

原图色相决定黑白混合滑块影响的区域，分离色调则按转换后的明暗着色。

1. 若无该工具，右键选项卡，选**添加工具 > 黑白**。勾选**启用黑白**激活混合。

2. 在**颜色灵敏度**中提高红色，让原本的红色变亮，或降低蓝色压暗蓝色区域。相近色相会同时受相邻滑块影响。

![原色 (红 · 绿 · 蓝) · 灰度 (分色亮度) · 分离色调 (阴影 → 高光)](./assets/controls.svg)

3. 两种颜色转灰后难以分辨时，反向移动对应滑块。相邻参数差距过大会强调过渡区的色噪。

4. 在**分离色调**中先略增**饱和度**，再分别设高光与阴影的**色相**。将一端饱和度归零可只给另一端着色。
