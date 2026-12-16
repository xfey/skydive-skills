---
name: lightroom-classic-external-editing
title: "在 Photoshop 中编辑、智能对象与回传文件"
description: "外部编辑指定送入 Photoshop 并返回目录的文件格式、色彩空间和位深度。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["外部编辑", "Photoshop", "智能对象", "TIFF"]
sources:
  - title: "Lightroom Classic 中的“外部编辑”首选项"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/work-with-external-editors/external-editing-preferences.html"
  - title: "在外部应用程序中打开 Lightroom Classic 照片"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/work-with-external-editors/open-lightroom-photos-external-applications.html"
  - title: "用Lightroom和Photoshop调整人像摄影后期流程-数码摄影网"
    url: "https://www.sheying5.com/sheyinghouqi/212.html"
---

# 在 Photoshop 中编辑、智能对象与回传文件

在 **Lightroom Classic > 偏好设置**（Windows **编辑 > 首选项**）的**外部编辑**选择 TIFF 或 PSD、色彩空间、位深度和**与原始照片堆叠**。大幅调色可用 16 位。

1. 按 **Cmd+E**（Windows **Ctrl+E**）执行**照片 > 在应用程序中编辑 > 在 Adobe Photoshop 中编辑**。Raw 带入修改设置。Camera Raw 版本不匹配时选**使用 Lightroom Classic 进行渲染**保留当前外观。
2. TIFF、PSD 或 JPEG 可选**编辑包含 Lightroom 调整的副本**生成新渲染文件。**编辑副本**与**编辑原始文件**跳过目录调整，后者会写回原文件。

![Raw 与调整 · PSD / TIFF · 保存回目录](./assets/controls.svg)

3. 要保留可调 Raw 设置，按 **Cmd+Option+X**（Windows **Ctrl+Alt+X**）**在 Photoshop 中作为智能对象打开**。双击图层缩览图可回到 Camera Raw。
4. 在 Photoshop 选**文件 > 保存**，保留建议名称与位置。回 Lightroom Classic 的原文件夹，展开堆叠即可找到回传文件。
