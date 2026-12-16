---
name: gimp-motion-blurs
title: "线性、圆周与缩放运动模糊"
description: "在直线轨迹、角向旋转和放射拖影之间选择。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["线性运动模糊", "圆周运动模糊", "缩放运动模糊", "角度", "滤镜"]
sources:
  - title: "GIMP 3.0 — Linear Motion Blur"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-motion-blur-linear.html"
  - title: "GIMP 3.0 — Circular Motion Blur"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-motion-blur-circular.html"
  - title: "GIMP 3.0 — Zoom Motion Blur"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-motion-blur-zoom.html"
---

# 线性、圆周与缩放运动模糊

三种滤镜的区别在于模糊方向如何随图像位置变化。

`滤镜 > 模糊 > 线性运动模糊`

1. 固定方向时按像素设长度、按度设角度。拖画布上的线与运动轴对齐。
2. 旋转用`滤镜 > 模糊 > 圆周运动模糊`。先定位中心，再调扫过的角度。
3. 旋转角相同时离中心越远拖影越长，检查最远的角是否模糊过度。

![线性 · 圆周 · 缩放](./assets/diagram.svg)

4. 从一点放射用`滤镜 > 模糊 > 缩放运动模糊`。先定中心，再逐渐加大模糊系数。
5. 查看图层边界有无截断拖影。可先扩大图层或对更大的副本应用滤镜，再用蒙版限制结果。
