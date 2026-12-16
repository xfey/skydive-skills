---
name: capture-one-normalize
title: "用取样值或 RGB 数值标准化颜色"
description: "标准化工具调整曝光与白平衡，让对应色块接近指定颜色和亮度。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["标准化", "目标取样", "白平衡", "曝光", "Normalize", "Pick Target Normalize", "White Balance", "Exposure"]
sources:
  - title: "The Normalize tool overview"
    url: "https://support.captureone.com/hc/en-us/articles/360002597998-The-Normalize-tool-overview"
  - title: "Achieving equal color and exposure across variants with the Normalize tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002576117-Achieving-equal-color-and-exposure-across-variants-with-the-Normalize-tool"
  - title: "Specifying color values by number in the Normalize tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002594057-Specifying-color-values-by-number-in-the-Normalize-tool"
---

# 用取样值或 RGB 数值标准化颜色

标准化工具调整曝光与白平衡，让对应色块接近指定颜色和亮度。

1. 在工具选项卡用**添加工具 > 标准化**。在参考变体上用**拾取标准化目标**点选受光均匀的哑光色块。

2. 有数值标准时点读数旁的色块，指定配置文件并输入 RGB 或 HSB。不同配置文件中相同数字可能代表不同颜色。

![取参考色 (均匀色块) · 目标 RGB (指定配置文件) · 应用 (匹配同一色块)](./assets/controls.svg)

3. 勾选**曝光**匹配明暗，勾选**白平衡**匹配颜色，也可同时选。需保留组内亮度差异时取消曝光。

4. 选目标照片，用**应用标准化**点同一色块。在各张照片上按色块实际位置重复取样。校正会影响整个变体。
