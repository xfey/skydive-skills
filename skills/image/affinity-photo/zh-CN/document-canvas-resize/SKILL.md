---
name: affinity-photo-document-canvas-resize
title: "调整文档大小、调整画布大小与重新采样"
description: "区分像素缩放、打印 DPI 和边界变化，并选择重新采样算法。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["DPI", "Lanczos 3", "重新采样", "调整文档大小", "调整画布大小", "关闭重新采样"]
sources:
  - title: "Affinity Photo 2 · 更改图像大小"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/SizeTransform/imageSize.html"
  - title: "Affinity Photo 2 · 更改画布尺寸"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/SizeTransform/canvasSize.html"
  - title: "Affinity Photo 2 · 键盘快捷方式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
  - title: "Affinity Photo 2 · 字段输入表达式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/expressions.html"
---

# 调整文档大小、调整画布大小与重新采样

区分像素缩放、打印 DPI 和边界变化，并选择重新采样算法。

1. 按 **⌘⌥I**（**Ctrl+Alt+I**）打开 **文档 > 调整文档大小**。关闭 **重新采样** 可仅改打印 DPI，像素数不变。打印宽度（英寸）等于像素宽度除以 DPI。

2. 启用 **重新采样** 并链接尺寸。输入 `50%` 可减半。取消尺寸链接后，在高度栏输入 `w/2` 可将高度设为宽度的一半。

![调整文档大小、调整画布大小与重新采样 · 调整文档大小 · 调整画布大小 · 关闭重新采样](./assets/controls.svg)

3. **最接近邻域** 保留像素硬边，**双线性** 适合快速缩小，**双三次** 放大更平滑。**Lanczos 3** 较锐利，其中不可分离比可分离稍慢。

4. 按 **⌘⌥C**（**Ctrl+Alt+C**）打开 **文档 > 调整画布大小**，仅改边界。**锚点** 固定指定边或角。居中锚点会把尺寸变化均分到两侧。
