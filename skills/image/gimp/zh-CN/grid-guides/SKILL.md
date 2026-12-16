---
name: gimp-grid-guides
title: "网格间距、参考线与吸附目标"
description: "把等距网格与单条定位线结合，单独控制各类吸附。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["配置网格", "吸附到网格", "参考线", "间距", "工作区"]
sources:
  - title: "GIMP 3.0 — Configure Grid…"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-image-configure-grid.html"
  - title: "GIMP 3.0 — New Guide (by Percent)"
    url: "https://docs.gimp.org/3.0/zh_CN/script-fu-guide-new-percent.html"
  - title: "GIMP 3.0 — Snap to Grid"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-view-snap-to-grid.html"
---

# 网格间距、参考线与吸附目标

网格配置属于图像，显示和吸附各有独立开关。

`图像 > 配置网格`

1. 断开水平和竖直间距的链接可设矩形网格。偏移量只移动网格原点，像素保持原位。
2. 分别开启`视图 > 显示网格`和`视图 > 吸附到网格`。要自由微调时关闭吸附。
3. 从标尺拖出固定位置的参考线，或用`图像 > 参考线 > 新建参考线（按百分比）`输入 **50** 建立中线。

![间距 · 50% 参考线 · 边缘吸附](./assets/diagram.svg)

4. 打开`视图 > 吸附到参考线`。若总吸到其他边缘，关闭同一菜单内的画布或边界吸附。
5. 按 **M** 拾取参考线，拖回标尺即可删除。常规位图导出不会带上参考线和显示网格。
