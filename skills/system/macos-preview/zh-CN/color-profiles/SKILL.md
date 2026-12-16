---
name: macos-preview-color-profiles
title: "软打样与指派颜色描述文件"
description: "模拟其他设备的显示效果，或更改已存颜色数值的解释方式。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["利用描述文件进行软打样", "指派描述文件", "色彩同步"]
sources:
  - title: "查看图像在另一个设备上的外观 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1098/mac"
  - title: "将颜色描述文件应用到图像 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw41540291/mac"
  - title: "查看 PDF 和图像的相关信息 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw9c94f0a4/mac"
---

# 软打样与指派颜色描述文件

模拟其他设备的显示效果，或更改已存颜色数值的解释方式。

1. `显示 > 利用描述文件进行软打样`列出色彩同步描述文件。选取目标打印机或显示器的描述文件以在屏幕上模拟其效果。

2. 软打样作用于窗口中的全部图像。在一致光线下切换描述文件，对照同一处中性色和饱和色区域。

3. 软打样保留图像数据与分辨率。判断后续调色效果前，先恢复原查看设置。

![来源 · RGB  /  软打样 · 屏幕模拟  /  指派 · 文件标签](./assets/diagram.svg)

4. 在`工具 > 显示检查器`（`⌘I`）的**一般信息**中查看嵌入的描述文件。若图像无标签且已知源色彩空间，选取`工具 > 指派描述文件`。

5. 选取匹配的源描述文件并点按**好**。指派会改变同一组通道数值的解释方式，显示的颜色可能随之变化。

6. 用`文件 > 复制`保留先前的标签。若需转换色彩空间并维持外观，必须重新计算数值，仅指派描述文件无法完成。
