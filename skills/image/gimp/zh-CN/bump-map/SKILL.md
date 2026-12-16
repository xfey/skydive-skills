---
name: gimp-bump-map
title: "凹凸映射的高度、照明与浮雕"
description: "用灰度高度场给另一层着光，保持像素位置。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["凹凸映射", "高度场", "光照角度", "浮雕", "滤镜"]
sources:
  - title: "GIMP 3.0 — Bump Map"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-bump-map.html"
  - title: "GIMP 3.0 — Layer Effects"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-using-layer-effects.html"
---

# 凹凸映射的高度、照明与浮雕

贴图明暗表示不同高度，对斜坡的照明产生立体感。

`滤镜 > 映射 > 凹凸映射`

1. 准备对位的灰度图。辅助输入可能强制合并，先再制目标层。
2. 打开高度贴图选择器，双击来源层。用偏移量将起伏对齐目标。
3. 方位角控制光线方向，仰角控制光源高度。低仰角可突出缓坡。

![高度场 · 光照角度 · 浮雕](./assets/diagram.svg)

4. 逐渐增加深度。反转贴图可交换凸起和凹陷。比较补偿选项能否抵消整体变暗。
5. 重复贴图启用平铺。检查相对的两边，再在最终合成中隐藏贴图层。
