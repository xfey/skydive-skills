---
name: gimp-noise-reduction
title: "降噪与中值模糊"
description: "抑制细噪点，同时保留窄轮廓和重复纹理。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["降噪", "中值模糊", "强度", "噪点", "滤镜"]
sources:
  - title: "GIMP 3.0 — Noise Reduction"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-noise-reduction.html"
  - title: "GIMP 3.0 — Median Blur"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-median-blur.html"
---

# 降噪与中值模糊

提高强度会减小局部变化，也会模糊真实纹理。先降噪再评估锐化。

`滤镜 > 增强 > 降噪`

1. 以 **100%** 查看来源，预览包含平滑区域、细纹理和高反差边缘。
2. 从最低有效强度开始，每次加一级，直到随机变化不再明显。
3. 在边缘处比较分割预览。窄轮廓开始粘连就降低强度。

![随机噪点 · 纹理 · 平滑区域](./assets/diagram.svg)

4. 孤立极值可试`滤镜 > 模糊 > 中值模糊`，用小半径和中位百分位数 **50**。邻域越大，移除的细节越宽。
5. 在 fx 列表中把降噪放到锐化下方。纹理区需减弱处理时给滤镜副本加蒙版。
