---
name: gimp-layer-masks
title: "图层蒙版的初始化、编辑与应用"
description: "选择蒙版来源，识别当前缩略图，区分应用和删除。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["添加图层蒙版", "编辑图层蒙版", "应用图层蒙版", "透明通道", "图层合成"]
sources:
  - title: "GIMP 3.0 — Add Layer Masks"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-layer-mask-add.html"
  - title: "GIMP 3.0 — The “Mask” Submenu"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-layer-mask-menu.html"
---

# 图层蒙版的初始化、编辑与应用

白色显示，黑色隐藏。50% 蒙版乘以 50% 不透明的像素，未计图层不透明度前覆盖度为 25%。

`图层 > 蒙版 > 添加图层蒙版`

1. 选白色从全显开始，选黑色从全隐开始，选**选区**载入当前选区。也能用已保存通道初始化。
2. 将透明度转移到蒙版可把现有透明信息移入可编辑的灰度图。保留原透明度再复制一份会让边缘重复衰减。
3. 点蒙版缩略图，取消残余选区，用黑白绘画。要改像素颜色先点回图像缩略图。

![灰度 · 蒙版缩略图 · 覆盖度](./assets/diagram.svg)

4. 用`图层 > 蒙版 > 显示图层蒙版`查看灰度，用`图层 > 蒙版 > 禁用图层蒙版`暂时旁路蒙版。
5. 应用会把蒙版写入透明通道。删除会移除蒙版，恢复被它隐藏的原像素。
