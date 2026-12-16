---
name: gimp-shadows-highlights
title: "阴影-高光的半径与色调范围"
description: "打开暗部并压低亮区，同时保留中间调反差。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["阴影-高光", "半径", "压缩", "局部反差", "色彩调整"]
sources:
  - title: "GIMP 3.0 — Shadows-Highlights"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-shadows-highlights.html"
  - title: "GIMP 3.0 — Common Features"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filters-common.html"
---

# 阴影-高光的半径与色调范围

校正依赖局部邻域。半径控制邻域尺度，压缩量限制作用的色调范围。

`颜色 > 阴影-高光`

1. 提高阴影值提亮暗部。先把高光放在零，单独观察改变。
2. 把高光调成负值压暗亮区。再大幅度的调整也不能重建缺失的通道细节。
3. 加大半径可拓宽过渡。按实际大小查看高反差边缘有无亮带或暗带。

![提亮阴影 · 色调范围 · 压低高光](./assets/diagram.svg)

4. 提高压缩量可把校正限定到两端，降低则让中间调也参与。
5. 分别调节阴影和高光颜色以抑制饱和度偏移。切换预览再确认。
