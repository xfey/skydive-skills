---
name: premiere-pro-lumetri-color-wheels
title: "Lumetri 色轮：明暗范围与亮度滑块"
description: "在阴影、中间调与高光中分别控制偏色方向和亮度。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "26.x"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["色轮与匹配", "阴影", "中间调", "高光"]
sources:
  - title: "在 Premiere 中使用色轮进行色彩校正"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/add-color-effects/correct-color-using-color-wheel.html"
  - title: "在 Premiere 中匹配镜头之间的颜色"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/add-color-effects/match-color-between-shots.html"
---

# Lumetri 色轮：明暗范围与亮度滑块

每个色轮对一段明暗范围施加偏色，旁边的滑块调节该范围亮度。

1. 选中剪辑，打开**窗口 > Lumetri 颜色 > 色轮与匹配**。暗部用**阴影**，中等亮度用**中间调**，亮部用**高光**。

2. 从中心向目标色拖动定位器。方向决定颜色，离中心越远偏色越强。校正偏色时向互补色小幅移动。

3. 向上拖竖向滑块提亮，向下压暗。压低阴影、抬高高光可拉开反差，色轮保持居中可避免主动加色。

![色轮方向与旁侧亮度滑块](./assets/controls.svg)

4. 打开**窗口 > Lumetri 示波器**。用亮度波形看明暗分布，用**分量显示（RGB）** 看通道平衡。相邻色轮影响范围有重叠。

5. 使用**应用匹配**时先匹配再微调色轮。若手动校正需独立保留，从 fx 菜单另加 Lumetri 实例。
