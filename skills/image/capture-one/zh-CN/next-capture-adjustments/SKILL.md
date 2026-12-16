---
name: capture-one-next-capture-adjustments
title: "下一个拍摄调整项与元数据来源"
description: "联机拍摄 > 下一个拍摄调整项可分别设置 ICC 配置文件、元数据、调整和样式的来源。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["下一个拍摄调整项", "从上一张复制", "从主变体复制", "元数据", "Next Capture Adjustments", "Copy from Last", "Copy from Primary", "Metadata"]
sources:
  - title: "Adding adjustments to captured images"
    url: "https://support.captureone.com/hc/en-us/articles/360002556677-Adding-adjustments-to-captured-images"
  - title: "Adding metadata to captured images"
    url: "https://support.captureone.com/hc/en-us/articles/360002556377-Adding-metadata-to-captured-images"
  - title: "Applying Styles and Presets to captured images"
    url: "https://support.captureone.com/hc/en-us/articles/360002557838-Applying-Styles-and-Presets-to-captured-images"
  - title: "Selecting the appropriate capture preview"
    url: "https://support.captureone.com/hc/en-us/articles/360002556797-Selecting-the-appropriate-capture-preview"
  - title: "Capture One 16.9.1 发行说明"
    url: "https://support.captureone.com/hc/zh-cn/articles/40617282859677"
---

# 下一个拍摄调整项与元数据来源

**联机拍摄 > 下一个拍摄调整项**可分别设置 ICC 配置文件、元数据、调整和样式的来源。

1. 在**所有其他项**选**从上一张复制**，把上一张的调整传给下一张。第二张上新增的修正会带到第三张。

2. 需固定参考时，将**相机 > 自动选择新拍摄 > 从不**设好，选参考图并用**从主变体复制**。白框选区一变，来源也会改变。

![从上一张复制 (1 → 2 → 3) · 从主变体复制 (1 → 2 和 3) · 剪贴板 (仅勾选项)](./assets/controls.svg)

3. 用**从剪贴板复制**限定调整项。在**元数据**中选**从主变体复制特定项**，仅带入指定 IPTC 字段，排除星级与颜色标签。

4. 在**样式**中指定样式或预设。要停止继承，分别将其他项与元数据改回**默认值**，样式改为**无**。
