---
name: capture-one-hdr-merge
title: "RAW 包围曝光与合并为 HDR"
description: "合并把多次独立曝光写成线性 DNG，再用高动态范围滑块调节结果。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["合并为 HDR", "自动对齐", "自动调整", "DNG", "Merge to HDR", "Auto Align", "Auto Adjust"]
sources:
  - title: "HDR merging overview"
    url: "https://support.captureone.com/hc/en-us/articles/4410014730257-HDR-merging-overview"
  - title: "HDR Merging Best Practice"
    url: "https://support.captureone.com/hc/en-us/articles/4413050020113-HDR-Merging-Best-Practice"
  - title: "The High Dynamic Range tool overview"
    url: "https://support.captureone.com/hc/en-us/articles/360002610558-The-High-Dynamic-Range-tool-overview"
---

# RAW 包围曝光与合并为 HDR

合并把多次独立曝光写成线性 DNG，再用高动态范围滑块调节结果。

1. 固定构图、光圈、焦点与感光度。可先拍三张，快门相隔 **2 EV**。最暗张保留高光，最亮张记录暗部细节。

2. 选择尺寸相同、原片在线的不同 RAW 文件，右键选**合并为 HDR**。同一 RAW 的多个变体不能提供额外曝光数据。

![−2 EV (保留高光) · 0 EV (中间调) · +2 EV (保留暗部) · HDR (线性 DNG)](./assets/controls.svg)

3. **自动对齐**补偿小幅位移。**自动调整**还会为新文件设置曝光、对比度、亮度、高动态范围和色阶。需自行映射影调时关闭。

4. 点**合并**。移动边缘出现伪影时减少参与帧数。用**图像 > 以默认设置合并为 HDR**可跳过对话框并开启两项自动选项。
