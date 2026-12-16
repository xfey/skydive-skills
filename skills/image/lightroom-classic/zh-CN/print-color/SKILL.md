---
name: lightroom-classic-print-color
title: "打印作业的分辨率、锐化与 ICC 色彩管理"
description: "打印作业决定重采样、介质锐化和由哪一端进行打印色彩转换。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["打印作业", "ICC", "分辨率", "打印锐化"]
sources:
  - title: "在 Lightroom Classic 中使用打印作业选项和设置"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/print-photos/print-job-options-settings.html"
  - title: "如何在 Lightroom Classic 中管理颜色"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/workspace/color-management.html"
  - title: "Photoshop Lightroom Classic 中的修改照片模块选项"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/develop-module-options.html"
  - title: "How do I print a 4\" x 6\" photo from Classic? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/print-from-classic/"
---

# 打印作业的分辨率、锐化与 ICC 色彩管理

打开**打印 > 打印作业 > 打印到**，选**打印机**或 **JPEG 文件**。最终输出关闭**以草稿模式打印**，使用完整分辨率数据。

1. 设置**打印分辨率**，单位为像素/英寸。10 英寸边长按 300 ppi 需 3000 像素。取消勾选可按指定版面尺寸使用照片的原生分辨率。
2. 启用**打印锐化**，按纸张选粗面或光面介质，强度从标准起。打印锐化作用于修改照片锐化和版面缩放之后。

![打样副本 · 纸张 ICC · 关闭驱动调色](./assets/controls.svg)

3. 由 Lightroom 管理颜色时，在**色彩管理 > 配置文件 > 其他**选对应纸张 ICC，沿用打样意图。在打印机驱动中关闭色彩校正。
4. 也可选**由打印机管理**，让驱动完成一次色彩转换。两种方式都需在驱动中指定与实物一致的介质和纸张尺寸。
