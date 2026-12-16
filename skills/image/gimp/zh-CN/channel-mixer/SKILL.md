---
name: gimp-channel-mixer
title: "通道混合器的系数矩阵"
description: "用三个输入分量构造每个输出通道，控制中性灰。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["通道混合器", "RGB 输入", "系数矩阵", "输出色", "色彩调整"]
sources:
  - title: "GIMP 3.0 — Channel Mixer"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-channel-mixer.html"
  - title: "GIMP 3.0 — The “Components” Submenu"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-colors-components-menu.html"
---

# 通道混合器的系数矩阵

矩阵每一行生成一个输出通道。对角线为 1、其余为 0 时还原输入。

`颜色 > 分量 > 通道混合器`

1. 使用 RGB。从单位矩阵开始，保留两行只改第三行。
2. 红输出可试 **0.8 R + 0.2 G + 0 B**。行和为 1，因此等值 RGB 仍是中性灰。
3. 交换红蓝时红行设 **0,0,1**，蓝行设 **1,0,0**，绿行保留 **0,1,0**。

![RGB 输入 · 系数矩阵 · 输出色](./assets/diagram.svg)

4. 负系数会减去分量，可能让通道超出范围。分通道检查直方图两端剪切。
5. 比较保持亮度与原始混合。需要严格按上述系数计算时关闭亮度保持。
