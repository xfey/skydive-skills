---
name: lightroom-classic-video-trim-frames
title: "图库视频裁切、海报帧与静帧提取"
description: "图库视频控件可设置播放范围、指定缩览图并提取可独立修改的静帧。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["视频", "裁切视频", "海报帧", "捕获帧"]
sources:
  - title: "如何在 Lightroom Classic 中处理视频"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/organize-photos-in-lightroom-classic/video-lightroom.html"
  - title: "如何将 Lightroom Classic 文件导出到磁盘或 CD"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/export-photos/export-files-disk-or-cd.html"
  - title: "在 Lightroom Classic 中使用“快速修改照片”面板"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/organize-photos-in-lightroom-classic/using-quick-develop-panel.html"
---

# 图库视频裁切、海报帧与静帧提取

在图库按 **E** 进入**放大视图**，视频下方显示播放控件。拖当前时间指示器浏览，在所需帧附近暂停。

1. 展开**裁切视频**并向内拖动起止标记。保留区间成为播放范围，重新打开控件可向外延长。
2. 定位到所需画面，执行**帧 > 设置海报帧**。此操作改变网格缩览图，片段入点保持不变。

![入点 · 海报帧 · 出点](./assets/controls.svg)

3. 选**帧 > 捕获帧**提取静帧。打开源文件夹或**所有照片**，展开堆叠，选中静帧按 **D** 修改照片。
4. 按 **Cmd+Shift+E**（Windows **Ctrl+Shift+E**）打开**文件 > 导出**。勾选**包括视频文件**并选 H.264 渲染裁切结果，选原始文件则保留源片段。
