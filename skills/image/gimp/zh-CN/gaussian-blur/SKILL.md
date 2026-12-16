---
name: gimp-gaussian-blur
title: "高斯模糊的轴向与边缘取样"
description: "控制横纵扩散、边界处理与反差保护。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["高斯模糊", "硬边", "均匀扩散", "仅 X 轴", "滤镜"]
sources:
  - title: "GIMP 3.0 — Gaussian Blur"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-gaussian-blur.html"
  - title: "GIMP 3.0 — Selective Gaussian Blur"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-gaussian-blur-selective.html"
---

# 高斯模糊的轴向与边缘取样

两项大小是以像素表示的标准差。扩散越大，压低的细节尺度越宽。

`滤镜 > 模糊 > 高斯模糊`

1. 链接 X 和 Y 得到均匀模糊。最终分辨率下细纹理从 **1–2 px** 试起，宽过渡再加大。
2. 断开链条，把 Y 降到接近零，主要沿水平方向模糊。交换数值可改为竖向。
3. 在图层边缘比较边界策略。钳制会重复边缘像素，采透明值可能削弱不透明边缘。

![硬边 · 均匀扩散 · 仅 X 轴](./assets/diagram.svg)

4. 按 100% 预览。关闭合并滤镜可保留可编辑效果。只柔化覆盖范围时改对蒙版缩略图做模糊。
5. 需保护反差时试`滤镜 > 模糊 > 选择性高斯模糊`。降低最大差值以排除差异大的邻近像素。
