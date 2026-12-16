---
name: lightroom-classic-dng-conversion
title: "转换为 DNG 与渲染为 DNG"
description: "转换为 DNG 可保留原始传感器数据，渲染为 DNG 则将当前外观固定到新文件中。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["转换为 DNG", "渲染为 DNG", "原始数据", "兼容"]
sources:
  - title: "如何在 Lightroom Classic 中管理文件夹中的照片"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/manage-catalogs-and-files/photos.html"
  - title: "如何在 Lightroom Classic 中指定导入选项"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/import-photos/photo-video-import-options.html"
  - title: "如何将 Lightroom Classic 文件导出到磁盘或 CD"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/export-photos/export-files-disk-or-cd.html"
---

# 转换为 DNG 与渲染为 DNG

在网格（**G**）多选后执行**图库 > 将照片转换为 DNG 格式**。放大、比较或筛选视图即使多选胶片中的照片也只转换现用照片。

1. 勾选**只转换原始文件**。按接收端最早的 Camera Raw 版本设**兼容**。需要完整原始数据时不要启用有损压缩。
2. **嵌入原始 Raw 文件**把原始相机文件封装进 DNG，会增大体积。**JPEG 预览**单独控制内嵌显示图。

![原始 Raw · 转换 · 原始数据 · 渲染 · 像素](./assets/controls.svg)

3. 转换后的 DNG 替代当前目录中的原片记录。取消勾选**转换成功后删除原始文件**可保留磁盘上的原片。
4. 要固定当前外观，在修改照片中右键选**渲染为 DNG**。胶片中新增的文件包含渲染后的 TIFF 数据，蒙版与镜头模糊已固化。修改这些参数需回原片。
