---
name: gimp-wavelet-scales
title: "小波分解的尺度层与残差"
description: "分开处理细纹理、较大结构和整体颜色。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["小波分解", "频率分离", "残差", "增益合并", "滤镜"]
sources:
  - title: "GIMP 3.0 — Wavelet Decompose"
    url: "https://docs.gimp.org/3.0/zh_CN/plug-in-wavelet-decompose.html"
  - title: "GIMP 3.0 — Layer Groups"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-layer-groups.html"
---

# 小波分解的尺度层与残差

小波分解生成可重建原图的图层组。首个尺度包含最细的细节，残差保留大范围色调。

`滤镜 > 增强 > 小波分解`

1. 根据像素尺寸选择尺度数量。增加尺度可继续分离更粗结构，也会占用更多内存。
2. 勾选创建图层组，可为每个细节层添加蒙版。保留生成的顺序和混合模式。
3. 查看合成时逐层切换可见性，定位不需要的纹理在哪个频段。

![细节 · 尺度图层 · 残差](./assets/diagram.svg)

4. 在对应尺度蒙版涂黑可局部抑制。降低该层不透明度可整体减弱而不改残差。
5. 大范围颜色变化可修改残差。比较整组与原图，保存 XCF 保留分解结果。
