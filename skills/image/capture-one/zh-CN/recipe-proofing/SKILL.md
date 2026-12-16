---
name: capture-one-recipe-proofing
title: "配方校样与屏幕、打印输出锐化"
description: "配方校样模拟单个配方的配置文件、缩放、压缩、锐化和水印。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["配方校样", "输出锐化", "校样配置文件", "水印", "Recipe Proofing", "Output Sharpening", "Proof Profile", "Watermark"]
sources:
  - title: "Recipe Proofing tool"
    url: "https://support.captureone.com/hc/en-us/articles/4403065121553-Recipe-Proofing-tool"
  - title: "Proofing recipes"
    url: "https://support.captureone.com/hc/en-us/articles/360002646358-Proofing-recipes"
  - title: "Adjustments tool"
    url: "https://support.captureone.com/hc/en-us/articles/360020904857-Adjustments-tool"
  - title: "Applying sharpening for printing"
    url: "https://support.captureone.com/hc/en-us/articles/360002636457-Applying-sharpening-for-printing"
  - title: "Auto adjust HDR"
    url: "https://support.captureone.com/hc/en-us/articles/360002610598-Auto-adjust-HDR"
---

# 配方校样与屏幕、打印输出锐化

配方校样模拟单个配方的配置文件、缩放、压缩、锐化和水印。

1. 选**查看 > 配方校样**或点眼镜图标。长按图标选择校样配方。**⌘E**（Windows **Ctrl+E**）单独切换曝光警告。

2. 在**导出**中高亮配方，按 100% 比较 JPEG 质量或缩放变化。单用校样配置文件只能预览颜色转换，无法完整模拟缩放与压缩。

![高亮配方 (预览单个配方) · 配方校样 (ICC · 尺寸 · JPEG) · 输出锐化 (100% 查看)](./assets/controls.svg)

3. 缩小输出时选**调整 > 锐化 > 屏幕输出锐化**。先调半径与阈值，再调数量。出现亮边则降低数量或半径。

4. 用**打印输出锐化**时先设物理尺寸和分辨率，再设观看**距离**及单位。尺寸或距离变化后重新校样。
