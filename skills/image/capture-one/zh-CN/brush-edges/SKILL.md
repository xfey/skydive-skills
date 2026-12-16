---
name: capture-one-brush-edges
title: "画笔流量、自动蒙版与魔术画笔容差"
description: "普通画笔沿笔迹累积蒙版浓度，魔术画笔从取样颜色向相似区域扩展。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["绘制蒙版", "流量", "魔术画笔", "自动蒙版", "Draw Mask", "Flow", "Magic Brush", "Auto Mask"]
sources:
  - title: "Modifying the Opacity and Flow sliders in the brush settings"
    url: "https://support.captureone.com/hc/en-us/articles/360002617917-Modifying-the-Opacity-and-Flow-sliders-in-the-brush-settings"
  - title: "Enabling Auto Mask (edge detection) option in brush settings"
    url: "https://support.captureone.com/hc/en-us/articles/360002625958-Enabling-Auto-Mask-edge-detection-option-in-brush-settings"
  - title: "Magic Brush"
    url: "https://support.captureone.com/hc/en-us/articles/4403193308049-Magic-Brush"
  - title: "Displaying masked areas"
    url: "https://support.captureone.com/hc/en-us/articles/360002623258-Displaying-masked-areas"
---

# 画笔流量、自动蒙版与魔术画笔容差

普通画笔沿笔迹累积蒙版浓度，魔术画笔从取样颜色向相似区域扩展。

1. 选调整图层，按 **B**，右键查看器。**硬度**控制边缘软硬，**不透明度**限制浓度，**流量**控制一笔内的累积速度。

2. 逐步叠加可用 100% 不透明度和 10% 流量。按 **M** 查看红色叠层，用 **E** 擦掉越界部分。

![流量 (逐次叠加) · 自动蒙版 (沿边描绘) · 魔术画笔 (取样扩展)](./assets/controls.svg)

3. 启用**自动蒙版**，沿反差边界画短笔。画笔利用局部颜色和明暗识别边缘。橡皮擦也可开启自动蒙版。

4. 按 **⇧B**（Windows **Shift+B**）轮换至**魔术画笔**，在区域内划线。降低**容差**收窄颜色范围，提高**细化边缘**柔化边界。按住 **⌥**（Windows **Alt**）擦除。
