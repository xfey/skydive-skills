---
name: gimp-histogram-range
title: "直方图通道与区间统计"
description: "量化两端剪切，并比较局部选区的色调分布。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["直方图", "强度分布", "区间计数", "对数刻度", "工作区"]
sources:
  - title: "GIMP 3.0 — Histogram Dialog"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-histogram-dialog.html"
  - title: "GIMP 3.0 — Histogram"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-colors-info-histogram.html"
---

# 直方图通道与区间统计

直方图按强度统计像素。框选一段色阶可量出图层中落入此范围的比例。

`窗口 > 可停靠对话框 > 直方图`

1. 选中单个图层。先建选区可限定统计区域。
2. 比较明度与红、绿、蓝单通道。一个通道已到端点时，其他通道可能仍有细节。
3. 在图表上拖出区间，对比区间计数与总像素数。

![强度分布 · 区间计数 · 对数刻度](./assets/diagram.svg)

4. 分别检查首尾两栏判断黑白剪切。单独的尖峰也可能来自大块纯色。
5. 改用对数纵轴可看清高峰旁边的小量像素。此操作只改变图表。
