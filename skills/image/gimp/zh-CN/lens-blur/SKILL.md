---
name: gimp-lens-blur
title: "镜头模糊的半径、高光与辅助输入"
description: "控制失焦光斑，用辅助图层调节模糊。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["镜头模糊", "亮点", "模糊光斑", "高光区间", "滤镜"]
sources:
  - title: "GIMP 3.0 — Lens Blur"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-lens-blur.html"
  - title: "GIMP 3.0 — Focus Blur"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-focus-blur.html"
  - title: "GIMP 3.0 — Layer Effects"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-using-layer-effects.html"
---

# 镜头模糊的半径、高光与辅助输入

镜头模糊把亮点扩散为圆斑，高光设置决定加强哪段亮度。

`滤镜 > 模糊 > 镜头模糊`

1. 使用辅助图像时先再制来源，3.0 可能要求合并。起初关闭辅助输入。
2. 增大半径，直到亮点在最终尺寸下达到目标大小。同时查看亮边和暗区。
3. 拖动高光阈值两端限定亮度区间，缩小范围后再提高高光系数。

![亮点 · 模糊光斑 · 高光区间](./assets/diagram.svg)

4. 启用辅助输入，选择图层或通道来改变模糊程度。用灰度斜坡比较线性蒙版解释。
5. 裁到输入范围可保持原边界。要在画布上设几何焦点区域，可用`滤镜 > 模糊 > 对焦模糊`。
