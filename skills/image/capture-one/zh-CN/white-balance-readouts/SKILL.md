---
name: capture-one-white-balance-readouts
title: "白平衡与固定颜色读数"
description: "先用中性色块校正，再分别固定肤色与中性区的读数，观察调整影响。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["白平衡", "色温", "色调", "颜色读数", "White Balance", "Kelvin", "Tint", "Color Readout", "Lab"]
sources:
  - title: "Setting a custom white balance using a gray card or chart"
    url: "https://support.captureone.com/hc/en-us/articles/360002590737-Setting-a-custom-white-balance-using-a-gray-card-or-chart"
  - title: "Adjusting by mode in the White Balance tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002590757-Adjusting-by-mode-in-the-White-Balance-tool"
  - title: "Setting multiple readouts"
    url: "https://support.captureone.com/hc/en-us/articles/360002604118-Setting-multiple-readouts"
  - title: "Working with color values"
    url: "https://support.captureone.com/hc/en-us/articles/360002597117-Working-with-color-values"
---

# 白平衡与固定颜色读数

先用中性色块校正，再分别固定肤色与中性区的读数，观察调整影响。

1. 在**白平衡**选**模式 > 拍摄时**恢复机身设置。用**拾取白平衡**点主体光线下未溢出的中性灰。直接点皮肤会把肤色中和。

2. 提高**开尔文**值使画面变暖，降低则变冷。用**色调**补偿绿与洋红的偏差。

![中性取样 (R ≈ G ≈ B) · 色温与色调 (蓝 ↔ 琥珀) · 颜色读数 (最多 20 个点)](./assets/controls.svg)

3. 长按颜色光标组，选**添加颜色读数**。单击固定最多 20 个点，拖动可移位。启用**始终显示颜色读数**后切工具仍可见。

4. 在**查看 > 读数格式**（旧版**Lab 读数**）选择 Lab。RGB 或 CMYK 油墨百分比取决于**校样配置文件**。比较肤色时保持配置文件一致。
