---
name: lightroom-classic-histogram-clipping
title: "直方图分区与白色色阶、黑色色阶剪切预览"
description: "直方图五个分区对应五个色调滑块，可分别查看通道剪切与黑白端点。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["直方图", "白色色阶", "黑色色阶", "剪切"]
sources:
  - title: "如何在 Lightroom Classic 中调整图像色调和颜色以及如何使用灰度"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/image-tone-color.html"
  - title: "如何用Lightroom调出浓浓旅行人文风-数码摄影网"
    url: "https://www.sheying5.com/sheyinghouqi/622.html"
---

# 直方图分区与白色色阶、黑色色阶剪切预览

按 **D** 进入**修改照片**，**直方图**在**基本**上方。从左到右依次对应黑色色阶、阴影、曝光度、高光和白色色阶，横拖可调对应区域。

1. 用**曝光度**定位中间调，**+1.00** 约提亮一挡。先降低**高光**、抬起**阴影**找回层次，再定端点。
2. 按住 **Option**（Windows **Alt**）右拖**白色色阶**。黑底中彩色表示部分通道剪切，白色表示三通道都剪切。要保留亮部纹理就回退。

![黑色色阶 · 曝光度 · 白色色阶](./assets/controls.svg)

3. 按同一修饰键左拖**黑色色阶**。白底上黑色表示三通道都触底。少量深黑点可按画面需要保留。
4. 按 **J** 同时切换两端警告。蓝色标出暗部剪切，红色标出亮部剪切。直方图上方两个三角可单独开关。

![通道剪切 · 剪切警告叠加](./assets/comparison.png)
