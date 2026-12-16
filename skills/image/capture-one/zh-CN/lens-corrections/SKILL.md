---
name: capture-one-lens-corrections
title: "镜头配置文件、边缘衰减与色边"
description: "镜头校正 > 配置文件决定 RAW 文件可用的光学校正项目。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["镜头校正", "制造商配置文件", "色差", "紫边", "衍射校正", "Lens Correction", "Manufacturer Profile", "Chromatic Aberration", "Purple Fringing", "Diffraction Correction"]
sources:
  - title: "Applying a specific lens profile"
    url: "https://support.captureone.com/hc/en-us/articles/360002582378-Applying-a-specific-lens-profile"
  - title: "Distortion correction"
    url: "https://support.captureone.com/hc/en-us/articles/360002583378-Distortion-correction"
  - title: "Reducing light falloff"
    url: "https://support.captureone.com/hc/en-us/articles/360002583458-Reducing-light-falloff"
  - title: "Diffraction correction"
    url: "https://support.captureone.com/hc/en-us/articles/360002583198-Diffraction-correction"
  - title: "Removing purple fringing"
    url: "https://support.captureone.com/hc/en-us/articles/360002583158-Removing-purple-fringing"
---

# 镜头配置文件、边缘衰减与色边

**镜头校正 > 配置文件**决定 RAW 文件可用的光学校正项目。

1. 比较**制造商配置文件**和对应的 Capture One 镜头配置文件。**锐度衰减**需要 Capture One 提供的数据，选制造商配置文件时不可调。

2. 裁剪前先调**畸变**。未列出的镜头有桶形畸变时可试**通用**，向内弯曲则试**通用枕形**。

![畸变 (拉直线条) · 光线衰减 (100% · 均匀照度) · 色差 (对齐通道)](./assets/controls.svg)

3. 将**光线衰减**提高到约 100% 可均衡照度。小光圈照片可启用**衍射校正**，锐化前按 100% 查看细节。

4. 勾选**色差**，点 **…** 分析残留色边。亮边周围的紫色用单独的**紫边**工具调节，也可在局部图层处理。
