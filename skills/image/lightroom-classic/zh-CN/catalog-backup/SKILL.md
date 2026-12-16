---
name: lightroom-classic-catalog-backup
title: "目录备份、完整性测试与还原"
description: "目录备份保存数据库记录和编辑信息，原片与导出文件需单独备份。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["目录设置", "备份", "完整性", "lrcat-data"]
sources:
  - title: "如何在 Lightroom Classic 中备份目录"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/manage-catalogs-and-files/back-catalog.html"
  - title: "如何在 Photoshop Lightroom Classic 中创建和管理目录"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/manage-catalogs-and-files/create-catalogs.html"
  - title: "How do I restore a Lightroom backup? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/how-do-i-restore-a-lightroom-backup/"
---

# 目录备份、完整性测试与还原

在 **Lightroom Classic > 目录设置**（Windows **编辑 > 目录设置**）的**常规 > 位置**点**显示**，确认正在使用的目录名称和文件夹。

1. 在**备份**中将**备份目录**设为下次退出或定期备份。退出 Lightroom Classic 时才触发计划对话框。
2. 选择另一块磁盘上的文件夹，勾选**备份前测试完整性**与**备份后优化目录**，点**备份**。

![备份 ZIP · .lrcat · .lrcat-data](./assets/controls.svg)

3. 还原时把指定日期的 ZIP 解压到单独文件夹。若有同名 **.lrcat-data**，与 **.lrcat** 放在一起，其中保存 AI 编辑所需数据。
4. 选**文件 > 打开目录**，指向还原的 **.lrcat**。先核对路径和最近编辑，再决定是否替换工作目录。重新连接原片磁盘。
