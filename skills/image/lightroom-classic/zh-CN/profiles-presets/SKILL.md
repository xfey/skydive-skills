---
name: lightroom-classic-profiles-presets
title: "配置文件、预设强度与自适应蒙版"
description: "配置文件改变渲染起点，预设写入保存的设置，也可逐张重新识别蒙版。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["配置文件", "预设", "数量", "自适应"]
sources:
  - title: "如何在 Lightroom Classic 中调整图像色调和颜色以及如何使用灰度"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/image-tone-color.html"
  - title: "应用预设"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/apply-presets.html"
  - title: "Lightroom Classic 蒙版工具"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/masking.html"
  - title: "How do I import Profiles and Presets into Classic? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/classic-import-profiles-presets/"
---

# 配置文件、预设强度与自适应蒙版

在**修改照片 > 基本 > 配置文件 > 浏览**打开网格。悬停预览 Adobe Raw、相机匹配或创意效果。应用配置文件会保留各调整滑块数值。

1. 支持强度调节的配置文件可调**数量**。换用 JPEG 或其他机身时，专用配置文件可能不可用。点星号加入收藏。要添加 XMP 或 ZIP 预设包，选**预设 > + > 导入预设**。
2. 点**预设 > + > 创建预设**。先全不选，再加可复用项。排除曝光度与白平衡可保留每张照片原有的独立校正。

![配置文件 · 保存的设置 · 逐张识别蒙版](./assets/controls.svg)

3. 可用时勾选**启用强度滑块**。**100** 为保存的强度，低于 100 减弱，高于 100 加强支持缩放的设置。
4. 将 AI 主体或天空蒙版纳入预设即可自适应。应用时重新计算选区，固定画笔笔触仍按原图坐标定位。
