---
name: capture-one-exposure-hdr
title: "曝光、高动态范围与溢出警告"
description: "曝光移动整体影调，高动态范围工具重新分配单张照片中的明暗。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["曝光", "高动态范围", "曝光警告", "Exposure", "High Dynamic Range", "Exposure Warning"]
sources:
  - title: "The High Dynamic Range tool overview"
    url: "https://support.captureone.com/hc/en-us/articles/360002610558-The-High-Dynamic-Range-tool-overview"
  - title: "Auto adjust HDR"
    url: "https://support.captureone.com/hc/en-us/articles/360002610598-Auto-adjust-HDR"
  - title: "Capture One Preferences/Settings: The Exposure tab"
    url: "https://support.captureone.com/hc/en-us/articles/360002487818-Capture-One-Preferences-Settings-The-Exposure-tab"
  - title: "Adjusting brightness in the Exposure tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002609938-Adjusting-brightness-in-the-Exposure-tool"
---

# 曝光、高动态范围与溢出警告

曝光移动整体影调，高动态范围工具重新分配单张照片中的明暗。

1. 在**调整 > 曝光**按挡调整曝光。**+1 EV** 相当于线性曝光值翻倍。**亮度**更侧重中间调。

2. 按 **⌘E**（Windows **Ctrl+E**）切换**曝光警告**。在**设置 > 曝光**中设高光阈值，并单独启用阴影警告。高光阈值默认为 **250**。

![曝光 (+1 EV · ×2) · 高光与阴影 (收拢两端) · 白色与黑色 (调整最亮和最暗处)](./assets/controls.svg)

3. 在**高动态范围**中向左拉**高光**找回亮部细节，向右推**阴影**打开暗部。完全剪切的通道没有可恢复的细节。

4. 最后调**白色**与**黑色**，控制极亮极暗区域并保留较宽范围的细节。警告按阈值显示，可能早于实际剪切。
