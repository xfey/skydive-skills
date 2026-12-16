---
name: lightroom-classic-remove-heal-clone
title: "移除、修复、仿制与生成式变体"
description: "移除用图像内容或 Firefly 填补选区，修复与仿制可拖动取样源。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["移除", "修复", "仿制", "生成式移除"]
sources:
  - title: "Remove Distractions with Lightroom Classic's Remove Tool"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/remove-tool.html"
  - title: "如何在 Lightroom Classic 中修饰照片"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/retouch-photos.html"
  - title: "Keyboard shortcuts for Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/introduction-to-lightroom-classic/keyboard-shortcuts.html"
---

# 移除、修复、仿制与生成式变体

按 **Q** 打开**修改照片 > 移除**。**修复**将样本纹理与目标色调融合，**仿制**直接复制样本像素。

1. 笔触略盖过瑕疵边缘。拖相连的源圆对齐纹理。用**羽化**柔化接缝，降低**不透明度**可透回原细节。
2. 选择**移除**，关闭**使用生成式 AI**可用本地图像内容填充。启用**检测对象**让粗略笔触扩展到对象和相关阴影。

![取样源 · 目标区 · 羽化](./assets/controls.svg)

3. 复杂空缺可联网启用**使用生成式 AI**。用**添加**与**减去**修整叠加，纳入关联倒影，再点**移除**。
4. 点箭头切换三个变体。**生成**可再取一组。选中图钉即可修改或删除这一处，不影响其他修复。
