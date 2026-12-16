---
name: libreoffice-draw-vectorize
title: "位图减色与矢量化"
description: "控制转换后的多边形细节，清理多余色块。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "颜色替换器", "变成多边形", "矢量化"]
sources:
  - title: "将位图图像转换成矢量图形"
    url: "https://help.libreoffice.org/latest/zh-CN/text/simpress/guide/vectorize.html"
  - title: "转换成多边形"
    url: "https://help.libreoffice.org/latest/zh-CN/text/simpress/01/13050200.html"
  - title: "替换颜色"
    url: "https://help.libreoffice.org/latest/zh-CN/text/sdraw/guide/eyedropper.html"
---

# 位图减色与矢量化

在 Draw 中选中位图。初步清理可打开`工具 > 颜色替换器`吸取源颜色。

1. 设置容差以及替换色或透明色。提高容差会纳入更多相近色调。

2. 选择`形状 > 转换 > 变成多边形`。颜色数量限制生成填充矢量区域时使用的调色板。

![位图 · 精简 · 矢量](./assets/draw-vectorize.svg)

3. 提高点缩减值可舍弃小于指定像素大小的区域。若因此产生多余间隙，可启用填洞。

4. 转换前更新预览。更多颜色可保留色调变化，也会生成更多需要编辑的多边形。
