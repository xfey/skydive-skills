---
name: capture-one-noise-reduction
title: "减少噪点、单像素与增强型降噪"
description: "先区分明暗颗粒、彩色斑块和孤立亮点，再分别设降噪强度。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["降噪", "亮度", "单像素", "增强型降噪", "Noise Reduction", "Luminance", "Single Pixel", "Enhanced Denoise"]
sources:
  - title: "The Noise Reduction tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002615758-The-Noise-Reduction-tool"
  - title: "Enhanced Denoise"
    url: "https://support.captureone.com/hc/en-us/articles/35840235353117-Enhanced-Denoise"
  - title: "Capture One · 增强型降噪"
    url: "https://www.captureone.com/zh/explore-features/whats-new/16-8"
---

# 减少噪点、单像素与增强型降噪

先区分明暗颗粒、彩色斑块和孤立亮点，再分别设降噪强度。

1. 以 100% 打开**细化 > 降噪**。提高**亮度**抑制暗部颗粒。降低**细节**使表面平滑，提高则保留纹理。

2. 提高**颜色**直到绿色或洋红杂点消退。分别观察微小彩色细节和中性暗区。

![亮度 (明暗波动) · 颜色 (彩色斑点) · 单像素 (孤立亮点)](./assets/controls.svg)

3. 长曝光产生的孤立亮点可少量使用**单像素**。数值过高会压掉真实细点。缩小导出时该滤镜可能不参与处理。

4. 16.8 起，受支持的拜耳阵列 RAW 可启用**应用增强型降噪**。各变体共用一次后台计算。**影响**控制亮度噪点，色噪与亮点自动处理。导出 DNG 不包含该结果。
