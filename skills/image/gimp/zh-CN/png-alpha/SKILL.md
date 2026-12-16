---
name: gimp-png-alpha
title: "PNG 透明通道、位深与压缩"
description: "导出透明边缘，区分压缩级别与颜色精度。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["PNG", "透明通道", "RGB 分量", "位深", "输出自动化"]
sources:
  - title: "GIMP 3.0 — Export Image as PNG"
    url: "https://docs.gimp.org/3.0/zh_CN/file-png-export.html"
  - title: "GIMP 3.0 — Add Alpha Channel"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-layer-alpha-add.html"
---

# PNG 透明通道、位深与压缩

PNG 压缩无损，像素格式和颜色转换仍可能改变结果。

`文件 > 导出为`，快捷键 **Cmd+Shift+E**（Windows/Linux 为 **Ctrl+Shift+E**）

1. 隐藏不透明背景，在棋盘格上查看合成，输入 **.png** 文件名。
2. 半透明边缘选带透明通道的 RGB。接收端支持时可用每通道 16 位保留高精度渐变。
3. 提高压缩级别可用更多编码时间换取较小文件。单独改变此设置不会改变解码后的像素。

![透明通道 · RGB 分量 · 位深](./assets/diagram.svg)

4. 后续纹理处理可能需要保留全透明像素的颜色值。检查当前图层配置下此选项是否可用。
5. 嵌入所需 ICC 特性文件，核对元数据开关。分别垫深浅底色重开，区分杂边和透明通道丢失。
