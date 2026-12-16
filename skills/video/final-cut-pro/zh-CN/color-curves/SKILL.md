---
name: final-cut-pro-color-curves
title: "用颜色曲线调整亮度对比与通道偏色"
description: "固定色调范围，分别调整 RGB 通道。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["颜色曲线", "亮度", "保留亮度"]
sources:
  - title: "Apple · 使用“颜色曲线”效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verf87ca7b62/mac"
  - title: "Apple · 显示视频观测仪"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver761cad58/mac"
---

# 用颜色曲线调整亮度对比与通道偏色

横轴是输入，纵轴是输出。对角线上的值保持不变。

1. 按 **⌘6** 选“添加校正 > 颜色曲线”。选“显示 > 单曲线”以便精细定位。

2. 在亮度曲线中央点按以固定中点。压低输入约 25% 处，抬高约 75% 处形成 S 曲线。中段斜率增加，对比度提高。

![输入 → 输出，亮度 · 提高对比、蓝色 · 暗调偏暖](./assets/diagram.svg)

3. 在蓝色曲线上压低暗调部分，使该范围偏黄。在较高位置另加控制点保护高光。

4. 按住 **⇧** 拖移可限制为水平或垂直移动，按住 **⌥** 拖移可微调。

5. 改变通道时启用“保留亮度”可保持整体亮度。降低“混合”可减弱整项校正。

![左侧为输入，右侧为施加 S 曲线后的相同灰阶和色块](./assets/comparison.png)
