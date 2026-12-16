---
name: capture-one-photoshop-roundtrip
title: "在 Photoshop 中编辑与打开文件的往返流程"
description: "编辑方式会渲染调整后的变体并登记派生文件，打开方式直接把现有文件交给外部应用。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["编辑方式", "打开方式", "往返编辑", "Edit With", "Open With", "Photoshop", "PSD", "TIFF"]
sources:
  - title: "Making image adjustments with an external editor"
    url: "https://support.captureone.com/hc/en-us/articles/360002638238-Making-image-adjustments-with-an-external-editor"
  - title: "Opening images in an external editor"
    url: "https://support.captureone.com/hc/en-us/articles/360002627737-Opening-images-in-an-external-editor"
  - title: "Modifying file settings when exporting images"
    url: "https://support.captureone.com/hc/en-us/articles/360002629917-Modifying-file-settings-when-exporting-images"
  - title: "Adjustments tool"
    url: "https://support.captureone.com/hc/en-us/articles/360020904857-Adjustments-tool"
---

# 在 Photoshop 中编辑与打开文件的往返流程

编辑方式会渲染调整后的变体并登记派生文件，打开方式直接把现有文件交给外部应用。

1. 选 RAW，执行**图像 > 编辑方式 > Adobe Photoshop**。若还要调影调，可用嵌入 RGB 配置文件的 16 位 TIFF 或 PSD。

2. 设置缩放与裁剪策略。**保留裁剪**按取景输出，**忽略裁剪**保留全画布。PSD 可用**裁剪为路径**携带路径。

![RAW (当前调整) · 编辑方式 (16 位 TIFF 或 PSD) · 打开方式 (重开已存图层)](./assets/controls.svg)

3. 在 Photoshop 编辑并存回同一文件。分层 PSD 启用**最大兼容性**，便于 Capture One 读取合成预览。原 RAW 独立保留。

4. 需修改已有图层时，对该 PSD 选**图像 > 打开方式**。再次使用编辑方式会重新渲染拼合副本。配方的**打开方式**栏可在导出后启动 Photoshop。
