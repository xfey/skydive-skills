---
name: capture-one-export-recipes
title: "多配方同时导出与输出尺寸"
description: "高亮配方名用于编辑设置，勾选复选框决定是否执行导出。这两种选择互相独立。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["导出配方", "ICC 配置文件", "缩放", "批量导出", "Export Recipes", "ICC Profile", "Scale", "Edit Selected"]
sources:
  - title: "Export Recipes"
    url: "https://support.captureone.com/hc/en-us/articles/360021057158-Export-Recipes"
  - title: "Modifying file settings when exporting images"
    url: "https://support.captureone.com/hc/en-us/articles/360002629917-Modifying-file-settings-when-exporting-images"
  - title: "Export overview"
    url: "https://support.captureone.com/hc/en-us/articles/4403021653649-Export-overview"
  - title: "Can’t export multiple images in Capture One"
    url: "https://support.captureone.com/hc/en-us/articles/30973425948445-Can-t-export-multiple-images-in-Capture-One"
---

# 多配方同时导出与输出尺寸

高亮配方名用于编辑设置，勾选复选框决定是否执行导出。这两种选择互相独立。

1. 选中变体，按 **⇧⌘E**（Windows **Ctrl+Shift+E**）开启**编辑所有选定项**，点**导出**。在**导出配方**点 **+** 或复制现有配方。

2. 高亮首个配方，在**格式和大小**选 JPEG、sRGB 和长边像素限制。第二个配方选 16 位 TIFF、交付用 ICC 配置文件及**固定 100%**，保留裁剪后的全部像素。

![3 个变体 (开启批量编辑) · 2 个配方 (同时勾选) · 6 个文件 (3 JPEG + 3 TIFF)](./assets/controls.svg)

3. 固定 100% 时，分辨率改变打印元数据。指定打印长度时，像素数等于英寸数乘以 ppi。例如 10 英寸、300 ppi 对应 3000 px。

4. 勾选两个配方，点一次**导出**。三个变体乘两个配方得到六个文件。按 **⌘D**（Windows **Ctrl+D**）可跳过对话框，沿用上次导出设置。
