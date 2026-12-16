---
name: affinity-photo-crop-straighten
title: "裁切比率、拉直与可恢复边界"
description: "在不重新采样的情况下重新构图，显示被裁内容或按画布明确修剪像素。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["裁切工具", "拉直", "无限制", "显示", "栅格化和修剪"]
sources:
  - title: "Affinity Photo 2 · 裁切工具"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Tools/tools_crop.html"
  - title: "Affinity Photo 2 · 裁切和拉直"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/SizeTransform/cropping.html"
  - title: "Affinity Photo 2 · 栅格化"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/LayerOperations/rasterizing.html"
  - title: "Affinity Photo 2 · 键盘快捷方式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 裁切比率、拉直与可恢复边界

在不重新采样的情况下重新构图，显示被裁内容或按画布明确修剪像素。

1. 按 **C** 使用 **裁切工具**。**无限制** 允许自由比例，按住 **Shift** 拖动可锁定当前比率。**原始比率** 和 **自定义比率** 固定比例，**重新采样** 指定输出尺寸。

2. 选择 **拉直**，沿应当水平或垂直的线条拖动。也可避开手柄按住 **⌘**（**Ctrl**）拖动。用 **O** 轮换覆盖，**⇧O**（**Shift+O**）翻转黄金螺旋。

![裁切比率、拉直与可恢复边界 · 无限制 · 显示 · 栅格化和修剪](./assets/controls.svg)

3. **暗化** 压暗裁切框之外的区域，**显示** 可查看上次裁切外的内容。按 **Return**（**Enter**）应用。普通裁切会保留图层越界像素。

4. 用 **文档 > 取消画布剪切** 将画布扩展到现存内容。**图层 > 栅格化和修剪** 会永久移除所选图层的越界部分。
