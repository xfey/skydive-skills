---
name: libreoffice-draw-boolean-shapes
title: "形状的合并、剪除与相交"
description: "根据重叠面积及叠放顺序构造单一形状。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "合并", "剪除", "相交"]
sources:
  - title: "结合对象与构造形状"
    url: "https://help.libreoffice.org/latest/zh-CN/text/sdraw/guide/combine_etc.html"
  - title: "排列"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/05250000.html"
---

# 形状的合并、剪除与相交

在 Draw 选中重叠的二维形状。操作前用`形状 > 排序`把基底置于后方。

1. `形状 > 合并`保留所有形状覆盖的区域，消除重叠部分的内部边界。

2. `形状 > 剪除`从最底层形状中切掉前景形状。叠放顺序决定保留的区域。

![合并 · 剪除 · 相交](./assets/draw-boolean-shapes.svg)

3. `形状 > 相交`只保留所选形状共有的区域。互不重叠时没有公共面积。

4. 结果沿用最底层对象的属性。之后若需独立编辑各原形状，可事先保留副本。
