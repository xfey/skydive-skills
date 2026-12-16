---
name: gimp-symmetry-painting
title: "镜面、曼陀罗与贴片对称绘画"
description: "围绕图像中的轴线反射、旋转或重复实时笔触。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["对称绘画", "镜面", "曼陀罗", "贴片", "绘画文字"]
sources:
  - title: "GIMP 3.0 — Symmetry Painting Dialog"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-symmetry-dialog.html"
  - title: "GIMP 3.0 — 画笔"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-paintbrush.html"
---

# 镜面、曼陀罗与贴片对称绘画

对称在绘画时生成额外印迹。以后移动对称轴不会改变已有像素。

`窗口 > 可停靠对话框 > 对称绘画`

1. 选绘画工具。在**镜面**中启用水平或竖直对称，把对应轴线拖到目标位置。
2. 中心对称会产生对角方向的印迹。禁用笔刷变换可保持非对称笔尖的朝向。
3. 在**曼陀罗**中定位中心并设笔触数量。一周共六笔时角间距为 **60°**。

![镜面 · 曼陀罗 · 贴片](./assets/diagram.svg)

4. 用**贴片**平移重复。设 X、Y 间隔、行偏移和重复上限，上限为零可在图像内不限次数重复。
5. 在独立图层靠近边界试一小笔。普通绘画前把对称切回无。
