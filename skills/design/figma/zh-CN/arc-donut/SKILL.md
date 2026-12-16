---
name: figma-arc-donut
title: "椭圆弧段的起始角、扫过比例与内径"
description: "用 Start、Sweep、Ratio 计算弧段覆盖范围、环宽及相邻弧段的起始位置。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [圆弧工具, 椭圆, 扫过角度, 内径比例]
sources:
  - title: "Arc tool: create arcs, semi-circles, and rings"
    url: "https://help.figma.com/hc/en-us/articles/360040450173-Arc-tool-create-arcs-semi-circles-and-rings"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 椭圆弧段的起始角、扫过比例与内径

椭圆可直接调整圆弧角度与内半径，保留可编辑的 Arc 参数。

- 按 **O** 创建椭圆。悬停在右边缘，上下拖动 **Arc** 手柄，显示三个调节点。

- **Start** 从最右侧的 0° 量起。**Sweep** 决定扫过比例。30% 对应 **108°**，改变正负号可反向。

- **Ratio** 表示内外半径之比。正圆环宽为 **外半径 × (1 − 比例)**。比例 70% 时，环宽为半径的 30%。

![三段圆弧从 0、180、288 度依次开始](./assets/arc-donut.svg)

- 连续弧段用 **Cmd+D**（Windows **Ctrl+D**）原位复制并保持同心。上一段起始角加带方向的扫过角即下一段起始角，超出一圈时可折回。若圆心错位，选中圆弧，在快捷操作 **Cmd+K**（Windows **Ctrl+K**）依次搜 **Align horizontal centers** 和 **Align vertical centers**。

- 设好 **Ratio** 后把 **Sweep** 拖回起点即可闭合。多段一起按 **Cmd+G**（Windows **Ctrl+G**）成组旋转，可统一调整起点。
