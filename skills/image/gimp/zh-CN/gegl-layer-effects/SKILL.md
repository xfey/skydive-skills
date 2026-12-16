---
name: gimp-gegl-layer-effects
title: "非破坏性 GEGL 图层效果与顺序"
description: "从 fx 列表重新打开滤镜，调整顺序，区分合并和隐藏。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["高斯模糊", "GEGL", "图层效果", "fx", "合并滤镜"]
sources:
  - title: "GIMP 3.0 — Layer Effects"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-using-layer-effects.html"
  - title: "GIMP 3.0 — Common Features"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filters-common.html"
  - title: "GIMP - GIMP 3.0 Release Notes"
    url: "https://www.gimp.org/release-notes/gimp-3.0.html"
---

# 非破坏性 GEGL 图层效果与顺序

3.0 会在 XCF 内保留兼容滤镜的可编辑状态。2.10 确认滤镜后直接改写像素。

`滤镜 > 模糊 > 高斯模糊`

1. 先选单个图层。兼容对话框中不要勾选**合并滤镜**，点**确定**。
2. 点图层名称旁的 **fx**，选中效果后用编辑按钮重开参数。切换眼睛图标比较结果。
3. 新效果放在顶端，渲染从下往上。用箭头比较先锐化再模糊与反过来的差异。

![基础图层 · 效果顺序 · 编辑或合并](./assets/diagram.svg)

4. 移除某行仅丢弃该效果。向下合并会把这层的全部效果写进像素。
5. 需要辅助图像的滤镜在 3.0 可能强制合并。此时先再制图层，保留可编辑的 XCF。
