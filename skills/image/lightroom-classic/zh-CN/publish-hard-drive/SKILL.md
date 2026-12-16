---
name: lightroom-classic-publish-hard-drive
title: "硬盘发布服务与重新发布队列"
description: "发布服务追踪固定输出文件夹中需要新增、更新或移去的照片。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["发布服务", "硬盘", "重新发布"]
sources:
  - title: "使用发布服务导出到硬盘"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/export-photos/export-hard-drive-using-publish.html"
  - title: "如何将 Lightroom Classic 文件导出到磁盘或 CD"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/export-photos/export-files-disk-or-cd.html"
---

# 硬盘发布服务与重新发布队列

在**图库 > 发布服务 > 硬盘**点**设置**，打开发布管理器。填写发布服务说明并选独立输出文件夹。

1. 统一设置文件名、格式、尺寸、元数据和锐化后存储。后续可从**发布服务 > + > 硬盘 > 编辑设置**更改。

2. 右键连接，选**创建已发布的文件夹**手工加入照片，或用**创建已发布的智能文件夹**按元数据规则自动收集。

![新增 · 已发布 · 修改后重新发布](./assets/controls.svg)

3. 拖缩览图到普通发布文件夹，打开后点**发布**输出新照片。后续修改会让照片进入**要发布的已修改照片**队列。

4. 移去已发布成员会进入**要移去的已删除照片**队列。再次发布前先查看该组，下次发布会移除这些输出副本，保留原片。
