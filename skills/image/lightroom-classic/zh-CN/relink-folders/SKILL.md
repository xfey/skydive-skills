---
name: lightroom-classic-relink-folders
title: "丢失的文件夹、照片重连与文件夹同步"
description: "查找丢失的文件夹可批量修复整支路径，保留原有目录编辑。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["文件夹", "丢失的照片", "查找", "同步文件夹"]
sources:
  - title: "如何在 Photoshop Lightroom Classic 中查找丢失的照片"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/manage-catalogs-and-files/locate-missing-photos.html"
  - title: "如何在 Photoshop Lightroom Classic 中创建和管理文件夹"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/manage-catalogs-and-files/create-folders.html"
  - title: "如何在 Photoshop Lightroom Classic 中创建和管理目录"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/manage-catalogs-and-files/create-catalogs.html"
  - title: "The Dangers of Synchronize Folder | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/synchronize-folder/"
---

# 丢失的文件夹、照片重连与文件夹同步

**图库 > 文件夹**用 **?** 标出失联目录。整盘离线时先接回磁盘，恢复卷名或 Windows 盘符。

1. 右键最上层丢失的父文件夹，选**查找丢失的文件夹**。指定同一层级的新位置，下级结构未变的照片会一并重连。
2. 旧路径仍在线时，用**更新文件夹位置**把记录指向新位置。此操作不会搬动两处磁盘文件。

![原路径 · ? · 重连父文件夹 · 子目录恢复](./assets/controls.svg)

3. 网格（**G**）中单张失联时点 **!**，选**查找**并核对文件名。勾选**查找邻近的丢失照片**批量连接同目录文件。
4. **图库 > 查找所有丢失的照片**列出剩余失联项。**同步文件夹**扫描新增与移除的文件。重新导入移走的原片可能产生没有原编辑的新记录。
