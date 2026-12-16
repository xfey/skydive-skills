---
name: gimp-visible-composite
title: "从可见项新建、合并与平整"
description: "区分保留来源的副本、局部合并和不透明底图。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["从可见项新建", "合并可见图层", "平整图像", "透明", "图层合成"]
sources:
  - title: "GIMP 3.0 — New from Visible"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-layer-new-from-visible.html"
  - title: "GIMP 3.0 — Merge Visible Layers"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-image-merge-layers.html"
  - title: "GIMP 3.0 — Flatten Image"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-image-flatten.html"
---

# 从可见项新建、合并与平整

可见性决定合成的输入，命令决定哪些来源图层会留下。

`图层 > 从可见项新建`

1. 先设好眼睛图标。此命令会在来源上方生成渲染图层，同时保留原层。
2. 隐藏快照后继续改下方图层。来源变化后需重新生成，快照不会联动更新。
3. 用`图像 > 合并可见图层`替换可见图层。扩展可保留画布外范围，也可按图像尺寸裁切。

![可见图层 · 合成快照 · 平整](./assets/diagram.svg)

4. 还需隐藏版本时取消丢弃不可见图层的选项。隐藏背景查看透明区。
5. `图像 > 平整图像`会丢弃隐藏图层并移除透明度。需要不透明交付件时在副本上操作。
