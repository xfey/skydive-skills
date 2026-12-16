---
name: gimp-color-to-alpha
title: "颜色到透明与杂边阈值"
description: "去除背景色成分，保留边缘的中间透明度。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["颜色到透明", "目标色", "过渡", "透明", "图层合成"]
sources:
  - title: "GIMP 3.0 — Color to Alpha…"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-color-to-alpha.html"
  - title: "GIMP 3.0 — Add Alpha Channel"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-layer-alpha-add.html"
---

# 颜色到透明与杂边阈值

颜色到透明会估计各像素含有多少目标色。内部的相近颜色也会受影响。

`颜色 > 颜色到透明`

1. 必要时先添加透明通道。用对话框滴管在均匀处取背景色。
2. 提高透明度阈值以清掉样本附近的小色差。过高会侵蚀细节。
3. 降低不透明度阈值，让相差较大的颜色保持全实。两阈值间留出柔边过渡。

![目标色 · 过渡 · 透明](./assets/diagram.svg)

4. 分别垫浅色和深色图层预览。残留色边常表示取样不准或过渡太窄。
5. 内部颜色接近背景时用选区限制处理范围。保存 XCF，导出带透明通道的 PNG 或 WebP。
