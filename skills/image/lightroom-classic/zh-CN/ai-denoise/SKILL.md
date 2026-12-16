---
name: lightroom-classic-ai-denoise
title: "降噪、原始细节与超分辨率"
description: "细节面板可按源文件类型选择 AI 降噪、优化 Raw 解码或将宽高分别放大两倍。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["降噪", "超分辨率", "原始细节", "AI 编辑状态"]
sources:
  - title: "增强原始图像中的细微之处"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/enhance-details.html"
  - title: "将元数据保存到外部附属文件"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/organize-photos-in-lightroom-classic/create-xmp-acr-files.html"
  - title: "What's New in Lightroom Classic 14.4, Mobile & Desktop (June 2025)? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/whats-new-in-lightroom-2025-06/"
---

# 降噪、原始细节与超分辨率

按 **D** 进入**修改照片 > 细节**。自 14.4 起可直接勾选这些功能，调整保留在当前照片上。保留目录配套的 **.lrcat-data** 以保存生成数据。

1. 支持的 Raw 或线性 DNG 可勾选**降噪**。在 100% 下从数量 30–50 试起，对照颗粒与细边。低反差纹理消失时回调。
2. **原始细节**改善 Bayer 和 X-Trans 马赛克 Raw 的插值，尺寸不变。已渲染的 JPEG 和合并的线性 DNG 没有这种马赛克数据。

![3000 × 2000 · 降噪 · 600 万 · 超分辨率 · 2400 万](./assets/controls.svg)

3. **超分辨率**把宽高各放大两倍，总像素变为四倍。JPEG 和 TIFF 也可使用，适用时已包含原始细节。深裁剪或大幅打印时再启用。
4. 增强宜先于移除与 AI 蒙版。更改后从 **AI 编辑状态**更新受影响的后续调整。用**同步设置**可对支持的文件批量排队处理。

![彩色噪点 · 降噪后](./assets/comparison.png)
