---
name: lightroom-classic-lens-blur
title: "镜头模糊的焦点范围、深度图与焦外成像"
description: "镜头模糊在估算深度上保留一段清晰范围，虚化更近或更远的区域。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["镜头模糊", "焦点范围", "焦外成像", "可视化深度"]
sources:
  - title: "Lightroom Classic 中的镜头模糊"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/lens-blur.html"
  - title: "Lightroom Classic 蒙版工具"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/masking.html"
---

# 镜头模糊的焦点范围、深度图与焦外成像

打开**修改照片 > 镜头模糊 > 应用**生成深度估计。选**主体焦点**自动识别，或选**点/区域焦点**，点取或框选目标平面。

1. 启用**可视化深度**。暖色代表近处，冷色代表远处，浅色带表示保留清晰的区域。
2. 拖焦点范围框整体可移动焦平面。向外拖任一端扩大清晰深度。窄范围可让前后景同时虚化。

![近景 · 清晰范围 · 远景](./assets/controls.svg)

3. 用**模糊量**控制虚化强度，选择**焦外成像**形状。**增强**突出高光光斑，**猫眼**改变边缘光斑形状。
4. 用**画笔优化 > 焦点**恢复误虚化的边缘，用**模糊**补掉清晰的空隙。同步时勾选**将焦点放在拍摄主体上**逐张识别。

![全景深 · 收窄焦点范围](./assets/comparison.png)
