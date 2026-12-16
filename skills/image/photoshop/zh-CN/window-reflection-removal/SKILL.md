---
name: photoshop-window-reflection-removal
title: "Camera Raw 移除反射的强度与品质"
description: "对比移除反射滑块两端，用独立原片显影保留误删的真实细节。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [Camera Raw, 移除反射, 玻璃, 干扰项移除]
sources:
  - title: "How to Remove Reflections in Adobe Camera Raw: Step-by-Step Guide | Camera Raw"
    url: "https://helpx.adobe.com/camera-raw/desktop/ai-and-generative-features/remove-reflections.html"
  - title: "在 Adobe Camera Raw 中打开、处理和保存图像 | Camera Raw"
    url: "https://helpx.adobe.com/cn/camera-raw/desktop/get-started/overview-and-setup/navigate-open-save-images-camera.html"
  - title: "How to Remove Reflections from glass in Photoshop with ai Reflection Removal - PhotoshopCAFE"
    url: "https://photoshopcafe.com/reflection-removal-in-photoshop/"
---

# Camera Raw 移除反射的强度与品质

在调整影调前先移除反射。此功能支持原始和非原始文件，适合分离大面积玻璃倒影。高光溢出处可恢复的细节有限。

1. 用 `文件 > 打开` 载入原片。按住 **Shift** 选 **打开对象**。执行 `图层 > 智能对象 > 通过拷贝新建智能对象`，双击上层缩略图。
2. 在 Camera Raw 打开 **移除 > 干扰项移除 > 反射**。勾选 **应用**，用 **品质 > 预览** 查看初步分离。
3. 对比 **0、+100、−100**。通常正端显示窗外，负端显示玻璃反射。若算法分反了，改用另一端。

![反射滑块，−100 · 反射，0 · 原图，+100 · 窗外](./assets/diagram.svg)

4. 屏幕查看选 **标准**，全分辨率输出选 **最佳**。细节丢失时将滑块往零回调，再点 **确定**。
5. 给校正后的智能对象加白色图层蒙版。在误删真实细节处刷黑，局部露出未处理的原图。

![处理品质，预览，标准，最佳](./assets/settings.svg)
