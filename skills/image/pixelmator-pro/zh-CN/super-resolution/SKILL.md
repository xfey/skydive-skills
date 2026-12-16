---
name: pixelmator-pro-super-resolution
title: "超分辨率与精确像素尺寸"
description: "选择自动放大，或指定目标尺寸和重新采样算法。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["超分辨率", "图像大小", "Lanczos"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中自动提高图像分辨率"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix1d6f0eac3/mac"
  - title: "在 Mac 版 Pixelmator Pro 中调整图像大小"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix1db05dd71/mac"
  - title: "Mac 版 Pixelmator Pro 中的键盘快捷键和手势"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix71a3304c4/mac"
---

# 超分辨率与精确像素尺寸

1. 选“图像 > 超分辨率”（⌥⌘U）自动放大文稿。这个机器学习放大功能也称 ML Super Resolution。

2. 固定输出尺寸时，改用“图像 > 图像大小”（⌥⌘I）。将单位设为像素，输入目标宽度或高度。

3. 保持“比例缩放”。宽高各放大两倍时总像素变为四倍。打印所需像素数等于英寸数乘每英寸像素数。

![最近的位置 / 插值缩放 / 智能保留细节](./assets/diagram.svg)

4. 从算法列表选“超分辨率”并点按“好”，一步达到目标尺寸，无需先执行自动放大。

5. Lanczos 适合细小纹理。“双线性”对相邻值插值。“最近的位置”直接复制像素，整数倍放大时能保留像素画的方块边缘。

6. 按 `⌘1` 查看细线后再锐化。“画布大小”（⌥⌘C）改变图层周围空间，不重新采样图像细节。
