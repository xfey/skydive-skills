---
name: gimp-scale-interpolation
title: "缩放图像与插值选择"
description: "选择重采样方式，限定只缩放单层或整个文档。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["缩放图像", "NoHalo", "LoHalo", "插值", "缩放图层"]
sources:
  - title: "GIMP 3.0 — Scale Image"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-image-scale.html"
  - title: "GIMP 3.0 — Scale Layer"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-layer-scale.html"
  - title: "GIMP 3.0 — Transform Tools"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tools-transform.html"
---

# 缩放图像与插值选择

像素尺寸改变时会重新采样，分辨率决定这些像素对应的物理长度。

`图像 > 缩放图像`

1. 单位设为像素，保持链条相连，只输入一边。两边各缩至 50% 后像素总数剩 25%。
2. 单层用`图层 > 缩放图层`。`图像 > 画布大小`只改可用空间，不重采样。
3. 整数倍保留清晰像素块时插值选**无**。线性和立方插值会计算相邻像素。

![原始网格 · 缩小尺寸 · 像素块](./assets/diagram.svg)

4. 缩小细节丰富的图像时比较 **NoHalo** 和 **LoHalo**。在 100% 检查高反差过渡的光晕或纹理损失。
5. 生成其他尺寸时回到全尺寸来源。连续缩小再放大会叠加插值损失。
