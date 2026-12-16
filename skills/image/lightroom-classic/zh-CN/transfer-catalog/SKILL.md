---
name: lightroom-classic-transfer-catalog
title: "导出为目录与合并已更改的照片"
description: "导出为目录可把选定记录带到另一台电脑，再将新增照片与修改合回主目录。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["导出为目录", "从其他目录导入", "智能预览"]
sources:
  - title: "如何在 Photoshop Lightroom Classic 中创建和管理目录"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/manage-catalogs-and-files/create-catalogs.html"
  - title: "如何从硬盘文件夹向 Photoshop Lightroom Classic 传输照片"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/import-photos/import-photos-video-catalog.html"
  - title: "如何在 Photoshop Lightroom Classic 中使用智能预览查看和编辑照片"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/viewing-photos/lightroom-smart-previews.html"
  - title: "Merging Catalogs - Stage 3 - Using Import from Another Catalog to Merge | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/merging-catalogs-3-import-catalog/"
---

# 导出为目录与合并已更改的照片

在网格（**G**）选片，执行**文件 > 导出为目录**。勾选**仅导出选定的照片**限制新目录范围。

1. **导出负片文件**会复制原片。轻量离线编辑可只选**构建/包括智能预览**，不带负片文件。包含现有预览可加快浏览。
2. 在第二台电脑上连同配套文件打开导出的 **.lrcat**。编辑完关闭子目录，在接收端打开主目录。

![主目录 · 外出子目录 · 合并编辑](./assets/controls.svg)

3. 选**文件 > 从其他目录导入**，指向编辑过的目录。新增照片可复制到指定位置，已在永久存储上的可直接添加。
4. 已更改的照片选**仅元数据和修改照片设置**以保留原片。勾选**将旧设置保留为虚拟副本**再导入，可同时保存两种处理。
