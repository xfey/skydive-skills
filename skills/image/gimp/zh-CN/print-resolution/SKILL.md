---
name: gimp-print-resolution
title: "打印大小、分辨率与页面定位"
description: "不重采样设定实际尺寸，避免打印驱动再次缩放。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["打印大小", "PPI", "打印", "页面设置", "输出自动化"]
sources:
  - title: "GIMP 3.0 — Print Size"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-image-print-size.html"
  - title: "GIMP 3.0 — Print"
    url: "https://docs.gimp.org/3.0/zh_CN/file-print-gtk.html"
  - title: "GIMP 3.0 — Scale Image"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-image-scale.html"
---

# 打印大小、分辨率与页面定位

打印英寸数等于像素数除以每英寸像素数。此处改分辨率会保留像素总数。

`图像 > 打印大小`

1. 保持 X、Y 分辨率联动以使用方形像素。**300 ppi** 下 3000 × 2400 像素对应 **10 × 8 英寸**。
2. 按毫米或英寸输入宽度推算所需分辨率。检查所得高度与有效 ppi。
3. 确需改变像素尺寸时用`图像 > 缩放图像`。单纯放大采样无法增加拍摄细节。

![像素数量 · 物理尺寸 · 页面定位](./assets/diagram.svg)

4. 提供打印插件时按 **Cmd+P**（Windows/Linux 为 **Ctrl+P**）打开`文件 > 打印`，选纸张、方向和位置。
5. 对照可打印范围检查页边距。要求精确尺寸时关闭额外的适应页面缩放，避免重复应用打印机配置。
