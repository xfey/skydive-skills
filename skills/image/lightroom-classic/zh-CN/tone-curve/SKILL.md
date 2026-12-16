---
name: lightroom-classic-tone-curve
title: "色调曲线的参数区域、点曲线与 RGB 通道"
description: "色调曲线用四个参数区域或复合与分通道控制点建立输入到输出的映射。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["色调曲线", "参数曲线", "点曲线", "RGB"]
sources:
  - title: "如何在 Lightroom Classic 中调整图像色调和颜色以及如何使用灰度"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/image-tone-color.html"
  - title: "如何用Lightroom调出浓浓旅行人文风-数码摄影网"
    url: "https://www.sheying5.com/sheyinghouqi/622.html"
---

# 色调曲线的参数区域、点曲线与 RGB 通道

按 **D** 打开**修改照片 > 色调曲线**。横轴从暗到亮为输入，纵轴为输出。对角线保持原值，上提控制点使对应色调变亮。

1. 选**参数曲线**。拖图下三个分界手柄，改变阴影、暗色调、亮色调与高光的范围。用目标调整工具可直接在照片上拖动相应色调。
2. 选复合**点曲线**，试用 **64 → 54**、**128 → 128**、**192 → 202**。中段变陡增加对比，中间锚点固定中灰。

![参数曲线分区 · 点曲线 · 输入 → 输出](./assets/controls.svg)

3. 抬左端点使黑位变灰，压右端点限制白位。水平段把多个输入映射到同一输出，会损失层次。
4. 选红、绿或蓝通道调色。压蓝加黄，压红加青。右键**删除控制点**或**拼合曲线**重置当前曲线，参数曲线调整仍独立保留。

![线性 · S 形曲线](./assets/comparison.png)
