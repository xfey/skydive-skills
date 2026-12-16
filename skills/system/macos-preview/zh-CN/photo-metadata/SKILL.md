---
name: macos-preview-photo-metadata
title: "检查 EXIF 与移除 GPS 坐标"
description: "查看相机元数据，区分移除位置与全面清理元数据。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["更多信息", "Exif", "TIFF", "GPS", "移除位置信息"]
sources:
  - title: "查看 PDF 和图像的相关信息 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw9c94f0a4/mac"
  - title: "查看照片的拍摄地点 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw19865/mac"
  - title: "给图像添加注解 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1501/mac"
---

# 检查 EXIF 与移除 GPS 坐标

查看相机元数据，区分移除位置与全面清理元数据。

1. 选取`工具 > 显示检查器`（`⌘I`）→ **一般信息**，查看文件大小、像素尺寸、分辨率以及可用的描述文件。

2. 打开**更多信息**。**Exif** 可能包含曝光时间、光圈和拍摄日期。即使文件是 JPEG，**TIFF** 也可能显示相机厂商、型号或软件。

3. 选取 **GPS** 或`工具 > 显示位置信息`。滚动到地图并点按**在“地图”中显示**。命令呈灰色表示“预览”未识别到位置。

![一般信息 · 尺寸  /  GPS · 坐标  /  移除 · 仅限位置](./assets/diagram.svg)

4. 用`文件 > 复制`制作共享副本。在`更多信息 > GPS`中点按可用的**移除位置信息**，再按 `⌘S` 保存副本。

5. 重新打开副本检查 GPS。原件、云端副本和图中可见的地标不受影响。日期、作者与相机标签仍可能保留。

6. “预览”没有通用的全部清除开关。若只需可见像素，可拷贝矩形选区，用`文件 > 从剪贴板新建`生成文件，再检查导出结果中残留的元数据。
