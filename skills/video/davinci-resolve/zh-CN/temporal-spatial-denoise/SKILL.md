---
name: davinci-resolve-temporal-spatial-denoise
title: "运动特效的时域降噪与空域降噪"
description: "在 Studio 中分开处理彩噪与亮度噪点，用突出显示差异检查误删的纹理。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [时域降噪, 空域降噪, 彩噪, Studio]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 调色师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 153 · Motion Effects"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# 运动特效的时域降噪与空域降噪

Studio 的 **时域降噪** 通过运动估计利用相邻帧，**空域降噪** 在单帧内平滑。分开调整亮度与色度阈值可保留细微的明暗纹理。

1. 按 **Shift+6** 到 `调色` 页，保留首节点用于降噪，按 **Option+S**（Windows **Alt+S**）添加后续调色节点，再选回 01，打开 `运动特效`。
2. 在 `时域降噪` 中将 `帧数` 设为 **2**，`运动估计类型` 选 `更好`，`运动范围` 选 `中`。在 `时域阈值` 中解除 `亮度` 和 `色度` 联动，彩噪较多时从 **5 / 15** 试起。

![运动边缘附近的静止区域可以利用相邻帧降噪](./assets/temporal.svg)

3. 开启 `突出显示`，点 **A/B** 切到 `突出显示差异`。若噪点中能认出轮廓，降低亮度阈值。运动边缘出现拖影时将帧数降至 **1**。
4. 关闭突出显示。仍有彩点时将 `空域降噪` 设为 `更好`，`半径` 选 `小`。解除阈值联动，从零逐渐加色度，直到彩点淡去。亮度保持接近零以保留皮肤纹理。

![差异模式中纯噪点与误删轮廓的对比](./assets/difference.svg)
